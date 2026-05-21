from __future__ import annotations

from datetime import date, datetime, timedelta
from hashlib import sha256
from typing import Any

from app.connectors.base import EventConnector


class StaticConnector(EventConnector):
    def __init__(self, source: str, template_events: list[dict[str, Any]]):
        self.source = source
        self.template_events = template_events

    async def fetch_events(self, city: str, start_date: date, end_date: date) -> list[dict[str, Any]]:
        return [event for event in self.template_events if event['city'].lower() == city.lower()]

    def normalize_event(self, raw_event: dict[str, Any]) -> dict[str, Any]:
        payload = {**raw_event}
        payload['source'] = self.source
        payload['content_hash'] = sha256(f"{payload['title']}|{payload['start_time']}|{payload.get('venue_name','')}|{payload['url']}".encode()).hexdigest()
        return payload


def sample_connectors() -> list[EventConnector]:
    tomorrow = datetime.utcnow() + timedelta(days=1)
    base_events = {
        'luma': [{
            'source_event_id': 'luma-uts-ai-founders',
            'title': 'AI Founder Breakfast at UTS',
            'description': 'Sydney AI founders, researchers and operators swap notes on applied AI products.',
            'start_time': tomorrow.isoformat(),
            'end_time': (tomorrow + timedelta(hours=2)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'UTS Building 11',
            'address': '81 Broadway, Ultimo NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.883,
            'longitude': 151.200,
            'category_json': {'categories': ['AI', 'Startup', 'Education']},
            'audience_json': {'audience': ['Founders', 'Builders']},
            'price_min': 0,
            'price_max': 0,
            'url': 'https://lu.ma/uts-ai-founder-breakfast',
            'image_url': 'https://images.example.com/uts-ai.jpg',
            'organizer': 'UTS',
            'raw_payload': {'connector': 'luma'},
            'quality_score': 8.8,
        }],
        'meetup': [{
            'source_event_id': 'meetup-web3-fishburners',
            'title': 'Web3 Security Meetup',
            'description': 'A deep dive into smart contract risk, wallet safety and security reviews for founders.',
            'start_time': (tomorrow + timedelta(days=1)).isoformat(),
            'end_time': (tomorrow + timedelta(days=1, hours=2)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'Fishburners',
            'address': '11 York St, Sydney NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.869,
            'longitude': 151.206,
            'category_json': {'categories': ['Web3', 'Cybersecurity']},
            'audience_json': {'audience': ['Developers', 'Founders']},
            'price_min': 0,
            'price_max': 25,
            'url': 'https://meetup.com/web3-security-sydney',
            'image_url': 'https://images.example.com/web3-security.jpg',
            'organizer': 'Fishburners',
            'raw_payload': {'connector': 'meetup'},
            'quality_score': 8.5,
        }],
        'humanitix': [{
            'source_event_id': 'humanitix-investor-night',
            'title': 'Startup Investor Night',
            'description': 'Investor intros, founder pitches and operator networking at Stone & Chalk.',
            'start_time': (tomorrow + timedelta(days=2)).isoformat(),
            'end_time': (tomorrow + timedelta(days=2, hours=3)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'Stone & Chalk',
            'address': '477 Pitt St, Haymarket NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.879,
            'longitude': 151.206,
            'category_json': {'categories': ['Startup', 'Investor']},
            'audience_json': {'audience': ['Founders', 'Investors']},
            'price_min': 20,
            'price_max': 45,
            'url': 'https://events.humanitix.com/startup-investor-night',
            'image_url': 'https://images.example.com/investor-night.jpg',
            'organizer': 'Stone & Chalk',
            'raw_payload': {'connector': 'humanitix'},
            'quality_score': 9.0,
        }],
        'bandsintown': [{
            'source_event_id': 'bands-laneway-live',
            'title': 'Laneway Live Indie Night',
            'description': 'A local live music showcase in Surry Hills.',
            'start_time': (tomorrow + timedelta(days=3)).isoformat(),
            'end_time': (tomorrow + timedelta(days=3, hours=4)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'Oxford Art Factory',
            'address': '38-46 Oxford St, Darlinghurst NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.879,
            'longitude': 151.215,
            'category_json': {'categories': ['Music', 'Art']},
            'audience_json': {'audience': ['Locals']},
            'price_min': 35,
            'price_max': 60,
            'url': 'https://bandsintown.com/e/laneway-live-sydney',
            'image_url': 'https://images.example.com/laneway-live.jpg',
            'organizer': 'Bandsintown',
            'raw_payload': {'connector': 'bandsintown'},
            'quality_score': 7.5,
        }],
        'timeout': [{
            'source_event_id': 'timeout-food-culture',
            'title': 'Sydney Night Noodle Market Preview',
            'description': 'Food, culture and live performances around the harbour.',
            'start_time': (tomorrow + timedelta(days=4)).isoformat(),
            'end_time': (tomorrow + timedelta(days=4, hours=5)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'Tumbalong Park',
            'address': '11 Harbour St, Sydney NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.874,
            'longitude': 151.202,
            'category_json': {'categories': ['Food', 'Art', 'Culture']},
            'audience_json': {'audience': ['Locals', 'Visitors']},
            'price_min': 0,
            'price_max': 25,
            'url': 'https://www.timeout.com/sydney/things-to-do/night-noodle-market-preview',
            'image_url': 'https://images.example.com/noodle-market.jpg',
            'organizer': 'Time Out Sydney',
            'raw_payload': {'connector': 'timeout'},
            'quality_score': 7.8,
        }],
        'city-of-sydney': [{
            'source_event_id': 'city-family-stem',
            'title': 'Family STEM Discovery Day',
            'description': 'Hands-on robotics, coding demos and kid-friendly science experiments.',
            'start_time': (tomorrow + timedelta(days=5)).isoformat(),
            'end_time': (tomorrow + timedelta(days=5, hours=4)).isoformat(),
            'timezone': 'Australia/Sydney',
            'venue_name': 'Sydney Town Hall',
            'address': '483 George St, Sydney NSW',
            'city': 'Sydney',
            'state': 'NSW',
            'country': 'Australia',
            'latitude': -33.873,
            'longitude': 151.207,
            'category_json': {'categories': ['Family', 'Education']},
            'audience_json': {'audience': ['Families']},
            'price_min': 0,
            'price_max': 0,
            'url': 'https://whatson.cityofsydney.nsw.gov.au/events/family-stem-discovery-day',
            'image_url': 'https://images.example.com/stem-day.jpg',
            'organizer': 'City of Sydney',
            'raw_payload': {'connector': 'city-of-sydney'},
            'quality_score': 8.1,
        }],
    }

    connectors = []
    for source_name in ['luma', 'eventbrite', 'humanitix', 'ticketmaster', 'bandsintown', 'meetup', 'manual-url', 'rss-page']:
        template = base_events.get(source_name) or base_events.get('luma', [])
        if source_name == 'eventbrite':
            template = base_events['humanitix']
        if source_name == 'ticketmaster':
            template = base_events['bandsintown']
        if source_name == 'manual-url':
            template = base_events['city-of-sydney']
        if source_name == 'rss-page':
            template = base_events['timeout']
        connectors.append(StaticConnector(source_name, template))
    return connectors
