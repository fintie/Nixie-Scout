from datetime import datetime, timedelta
from uuid import uuid4

from app.core.database import Base, SessionLocal, engine
from app.models.db import Event, User


Base.metadata.create_all(bind=engine)


def main():
    db = SessionLocal()
    try:
        if not db.query(User).first():
            users = [
                User(
                    id=str(uuid4()),
                    phone_number='+61400000001',
                    whatsapp_opt_in=True,
                    city='Sydney',
                    radius_km=20,
                    raw_interest_text='Sydney AI startup events, Web3 security, founder networking, investor events',
                    interests_json={'topics': ['AI', 'Startup', 'Web3', 'Investor']},
                    notification_frequency='DAILY',
                    status='ACTIVE',
                ),
                User(
                    id=str(uuid4()),
                    phone_number='+61400000002',
                    whatsapp_opt_in=True,
                    city='Sydney',
                    radius_km=15,
                    raw_interest_text='family STEM, food and culture, live music',
                    interests_json={'topics': ['Family', 'Education', 'Food', 'Music']},
                    notification_frequency='WEEKLY',
                    status='ACTIVE',
                ),
            ]
            db.add_all(users)

        if not db.query(Event).first():
            start = datetime.utcnow()
            events = [
                Event(id=str(uuid4()), source='luma', source_event_id='seed-1', title='AI Founder Event at UTS', description='AI education and startup networking.', start_time=start + timedelta(days=1), end_time=start + timedelta(days=1, hours=2), timezone='Australia/Sydney', venue_name='UTS', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['AI', 'Startup']}, audience_json={'audience': ['Founders']}, url='https://lu.ma/uts-ai-founder-breakfast', raw_payload={'seed': True}, content_hash='seed-1', quality_score=8.8),
                Event(id=str(uuid4()), source='meetup', source_event_id='seed-2', title='Web3 Security Meetup at Fishburners', description='Web3 security and wallet safety.', start_time=start + timedelta(days=2), end_time=start + timedelta(days=2, hours=2), timezone='Australia/Sydney', venue_name='Fishburners', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['Web3', 'Cybersecurity']}, audience_json={'audience': ['Developers']}, url='https://meetup.com/web3-security-sydney', raw_payload={'seed': True}, content_hash='seed-2', quality_score=8.5),
                Event(id=str(uuid4()), source='humanitix', source_event_id='seed-3', title='Startup Investor Night at Stone & Chalk', description='Investor intros and founder networking.', start_time=start + timedelta(days=3), end_time=start + timedelta(days=3, hours=3), timezone='Australia/Sydney', venue_name='Stone & Chalk', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['Startup', 'Investor']}, audience_json={'audience': ['Founders', 'Investors']}, url='https://events.humanitix.com/startup-investor-night', raw_payload={'seed': True}, content_hash='seed-3', quality_score=9.1),
                Event(id=str(uuid4()), source='bandsintown', source_event_id='seed-4', title='Live Music Event from Bandsintown', description='Local indie night in Surry Hills.', start_time=start + timedelta(days=4), end_time=start + timedelta(days=4, hours=3), timezone='Australia/Sydney', venue_name='Oxford Art Factory', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['Music']}, audience_json={'audience': ['Locals']}, url='https://bandsintown.com/e/laneway-live-sydney', raw_payload={'seed': True}, content_hash='seed-4', quality_score=7.6),
                Event(id=str(uuid4()), source='timeout', source_event_id='seed-5', title='Food and Culture Event from Time Out', description='Harbour food and culture festival.', start_time=start + timedelta(days=5), end_time=start + timedelta(days=5, hours=4), timezone='Australia/Sydney', venue_name='Tumbalong Park', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['Food', 'Art']}, audience_json={'audience': ['Locals']}, url='https://www.timeout.com/sydney/things-to-do/night-noodle-market-preview', raw_payload={'seed': True}, content_hash='seed-5', quality_score=7.9),
                Event(id=str(uuid4()), source='city-of-sydney', source_event_id='seed-6', title='Family STEM Event from City of Sydney', description='Robotics and kid-friendly science.', start_time=start + timedelta(days=6), end_time=start + timedelta(days=6, hours=4), timezone='Australia/Sydney', venue_name='Sydney Town Hall', city='Sydney', state='NSW', country='Australia', category_json={'categories': ['Family', 'Education']}, audience_json={'audience': ['Families']}, url='https://whatson.cityofsydney.nsw.gov.au/events/family-stem-discovery-day', raw_payload={'seed': True}, content_hash='seed-6', quality_score=8.2),
            ]
            db.add_all(events)

        db.commit()
        print('Seeded Nixie Scout sample users and events.')
    finally:
        db.close()


if __name__ == '__main__':
    main()
