from __future__ import annotations

from contextlib import asynccontextmanager
from datetime import datetime
from uuid import uuid4

from fastapi import Depends, FastAPI, HTTPException, Query, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.connectors.sources import sample_connectors
from app.core.database import Base, engine, get_db
from app.models.db import Event, MessageLog, Recommendation, User
from app.models.schemas import (
    AdminSendTestRequest,
    EventImportRequest,
    EventResponse,
    InterestUpdateRequest,
    RecommendationResponse,
    RecommendationRunRequest,
    SignupRequest,
    UserResponse,
)
from app.services.dedup import is_duplicate
from app.services.llm import LLMService
from app.services.metrics import compute_metrics
from app.services.recommendations import format_digest, score_event_for_user
from app.services.whatsapp import WhatsAppService


llm_service = LLMService()
whatsapp_service = WhatsAppService()
connectors = sample_connectors()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title='Nixie Scout API', lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


def user_to_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        phoneNumber=user.phone_number,
        city=user.city,
        rawInterestText=user.raw_interest_text,
        status=user.status,
        createdAt=user.created_at,
    )


@app.get('/health')
def health_check():
    return {'ok': True, 'timestamp': datetime.utcnow().isoformat()}


@app.post('/api/signup', response_model=UserResponse)
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    existing = db.scalar(select(User).where(User.phone_number == payload.phoneNumber))
    if existing:
        existing.city = payload.city
        existing.raw_interest_text = payload.rawInterestText
        existing.whatsapp_opt_in = payload.whatsappOptIn
        existing.interests_json = {'topics': [part.strip() for part in payload.rawInterestText.split(',') if part.strip()]}
        db.add(existing)
        db.commit()
        db.refresh(existing)
        return user_to_response(existing)

    user = User(
        id=str(uuid4()),
        phone_number=payload.phoneNumber,
        whatsapp_opt_in=payload.whatsappOptIn,
        city=payload.city,
        radius_km=payload.radiusKm,
        raw_interest_text=payload.rawInterestText,
        interests_json={'topics': [part.strip() for part in payload.rawInterestText.split(',') if part.strip()]},
        notification_frequency=payload.notificationFrequency,
        status='ACTIVE',
    )
    db.add(user)
    db.add(MessageLog(
        id=str(uuid4()),
        user_id=user.id,
        direction='OUTBOUND',
        content=whatsapp_service.send_welcome(user.phone_number)['message'],
        payload={'type': 'welcome'},
        status='queued',
    ))
    db.commit()
    db.refresh(user)
    return user_to_response(user)


@app.post('/api/users/{user_id}/interests', response_model=UserResponse)
def update_interests(user_id: str, payload: InterestUpdateRequest, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    user.raw_interest_text = payload.rawInterestText
    user.interests_json = {'topics': [part.strip() for part in payload.rawInterestText.split(',') if part.strip()]}
    db.add(user)
    db.commit()
    db.refresh(user)
    return user_to_response(user)


@app.get('/api/events', response_model=list[EventResponse])
def list_events(city: str | None = Query(default=None), db: Session = Depends(get_db)):
    stmt = select(Event).order_by(Event.start_time.asc())
    if city:
        stmt = stmt.where(Event.city == city)
    events = db.scalars(stmt).all()
    return [
        EventResponse(
            id=event.id,
            title=event.title,
            source=event.source,
            city=event.city,
            startTime=event.start_time,
            url=event.url,
            qualityScore=event.quality_score,
            categoryJson=event.category_json,
        )
        for event in events
    ]


@app.post('/api/events/import')
def import_event(payload: EventImportRequest, db: Session = Depends(get_db)):
    event = Event(
        id=str(uuid4()),
        source=payload.source,
        source_event_id=str(uuid4()),
        title='Manual imported event',
        description=f'Manually imported from {payload.url}',
        start_time=datetime.utcnow(),
        timezone='Australia/Sydney',
        city='Sydney',
        category_json={'categories': ['General']},
        audience_json={'audience': ['General public']},
        url=payload.url,
        raw_payload={'url': payload.url},
        content_hash=str(uuid4()),
        quality_score=6.0,
    )
    db.add(event)
    db.commit()
    return {'ok': True, 'eventId': event.id}


@app.post('/api/recommendations/run')
async def run_recommendations(payload: RecommendationRunRequest, db: Session = Depends(get_db)):
    users = [db.get(User, payload.userId)] if payload.userId else db.scalars(select(User).where(User.status == 'ACTIVE')).all()
    users = [user for user in users if user]

    for connector in connectors:
        raw_events = await connector.fetch_events('Sydney', datetime.utcnow().date(), datetime.utcnow().date())
        for raw_event in raw_events:
            normalized = connector.normalize_event(raw_event)
            if not connector.validate_event(normalized):
                continue

            duplicate = False
            existing_events = db.scalars(select(Event)).all()
            for existing in existing_events:
                existing_dict = {
                    'source': existing.source,
                    'source_event_id': existing.source_event_id,
                    'title': existing.title,
                    'start_time': existing.start_time.isoformat(),
                    'venue_name': existing.venue_name,
                    'url': existing.url,
                }
                if is_duplicate(existing_dict, normalized):
                    duplicate = True
                    break
            if duplicate:
                continue

            enrichment = llm_service.enrich_event(normalized['title'], normalized['description'])
            event = Event(
                id=str(uuid4()),
                source=normalized['source'],
                source_event_id=normalized['source_event_id'],
                title=normalized['title'],
                description=normalized['description'],
                start_time=datetime.fromisoformat(normalized['start_time']),
                end_time=datetime.fromisoformat(normalized['end_time']) if normalized.get('end_time') else None,
                timezone=normalized['timezone'],
                venue_name=normalized.get('venue_name'),
                address=normalized.get('address'),
                city=normalized['city'],
                state=normalized.get('state'),
                country=normalized.get('country', 'Australia'),
                latitude=normalized.get('latitude'),
                longitude=normalized.get('longitude'),
                category_json={'categories': enrichment['categories']},
                audience_json={'audience': enrichment['audience'], 'personas': enrichment['recommended_personas']},
                price_min=normalized.get('price_min'),
                price_max=normalized.get('price_max'),
                url=normalized['url'],
                image_url=normalized.get('image_url'),
                organizer=normalized.get('organizer'),
                raw_payload=normalized.get('raw_payload', {}),
                content_hash=normalized['content_hash'],
                quality_score=normalized.get('quality_score', 0),
            )
            db.add(event)
    db.commit()

    events = db.scalars(select(Event)).all()
    created = 0
    for user in users:
        user_embedding = llm_service.embed_text(user.raw_interest_text)
        scored = []
        for event in events:
            if event.city.lower() != user.city.lower():
                continue
            event_payload = {
                'embedding': llm_service.embed_text(f'{event.title} {event.description}'),
                'category_json': event.category_json,
                'organizer': event.organizer,
                'quality_score': event.quality_score,
                'city': event.city,
            }
            user_payload = {
                'embedding': user_embedding,
                'interests_json': user.interests_json,
                'city': user.city,
            }
            score, reason = score_event_for_user(user_payload, event_payload)
            scored.append((score, reason, event))

        top_matches = sorted(scored, key=lambda item: item[0], reverse=True)[:5]
        digest_payload = []
        for score, reason, event in top_matches:
            existing = db.scalar(select(Recommendation).where(Recommendation.user_id == user.id, Recommendation.event_id == event.id))
            if not existing:
                recommendation = Recommendation(
                    id=str(uuid4()),
                    user_id=user.id,
                    event_id=event.id,
                    score=score,
                    reason=reason,
                )
                db.add(recommendation)
                created += 1
            digest_payload.append({
                'title': event.title,
                'venue_name': event.venue_name,
                'city': event.city,
                'start_time': event.start_time.strftime('%a %d %b %I:%M %p'),
                'reason': reason,
                'url': event.url,
            })
        if digest_payload:
            message = format_digest(digest_payload)
            db.add(MessageLog(
                id=str(uuid4()),
                user_id=user.id,
                direction='OUTBOUND',
                content=message,
                payload={'type': 'digest'},
                status='queued',
            ))
    db.commit()
    return {'ok': True, 'recommendationsCreated': created}


@app.get('/api/recommendations/{user_id}', response_model=list[RecommendationResponse])
def get_recommendations(user_id: str, db: Session = Depends(get_db)):
    stmt = select(Recommendation, Event).join(Event, Recommendation.event_id == Event.id).where(Recommendation.user_id == user_id).order_by(Recommendation.score.desc())
    rows = db.execute(stmt).all()
    return [
        RecommendationResponse(
            eventId=event.id,
            title=event.title,
            score=recommendation.score,
            reason=recommendation.reason,
            startTime=event.start_time,
            url=event.url,
        )
        for recommendation, event in rows
    ]


@app.get('/api/whatsapp/webhook')
async def whatsapp_webhook_verify(
    hub_mode: str = Query(alias='hub.mode'),
    hub_verify_token: str = Query(alias='hub.verify_token'),
    hub_challenge: str = Query(alias='hub.challenge'),
):
    challenge = whatsapp_service.verify_webhook(hub_mode, hub_verify_token, hub_challenge)
    if challenge is None:
        raise HTTPException(status_code=403, detail='Webhook verification failed')
    return Response(content=challenge, media_type='text/plain')


@app.post('/api/whatsapp/webhook')
async def whatsapp_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.json()
    message_text = payload.get('text', '')
    parsed = whatsapp_service.parse_command(message_text)
    db.add(MessageLog(
        id=str(uuid4()),
        direction='INBOUND',
        content=message_text,
        payload={'parsed': parsed, 'raw': payload},
        status='received',
    ))
    db.commit()
    return {'ok': True, 'parsed': parsed}


@app.post('/api/admin/send-test')
def admin_send_test(payload: AdminSendTestRequest, db: Session = Depends(get_db)):
    user = db.get(User, payload.userId)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    queued = whatsapp_service.send_digest(user.phone_number, payload.message)
    db.add(MessageLog(
        id=str(uuid4()),
        user_id=user.id,
        direction='OUTBOUND',
        content=payload.message,
        payload=queued,
        status='queued',
    ))
    db.commit()
    return queued


@app.post('/api/unsubscribe')
def unsubscribe(phoneNumber: str, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.phone_number == phoneNumber))
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    user.status = 'UNSUBSCRIBED'
    db.add(user)
    db.commit()
    return {'ok': True}


@app.delete('/api/users/{user_id}')
def delete_user(user_id: str, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    user.status = 'DELETED'
    user.phone_number = f'deleted-{user.id}'
    db.add(user)
    db.commit()
    return {'ok': True, 'deleted': user_id}


@app.get('/api/admin/metrics')
def admin_metrics(db: Session = Depends(get_db)):
    users = db.scalars(select(User)).all()
    events = db.scalars(select(Event)).all()
    logs = db.scalars(select(MessageLog)).all()
    payload = compute_metrics(
        [
            {'status': log.status, 'created_at': log.created_at.isoformat()}
            for log in logs
        ],
        [
            {'status': user.status}
            for user in users
        ],
        [
            {'source': event.source, 'created_at': event.created_at.isoformat()}
            for event in events
        ],
    )
    return payload
