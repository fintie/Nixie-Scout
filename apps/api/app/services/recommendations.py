from __future__ import annotations

from math import sqrt
from typing import Any


def cosine_similarity(a: list[float], b: list[float]) -> float:
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sqrt(sum(x * x for x in a))
    norm_b = sqrt(sum(y * y for y in b))
    if not norm_a or not norm_b:
        return 0.0
    return dot / (norm_a * norm_b)


def score_event_for_user(user: dict[str, Any], event: dict[str, Any]) -> tuple[float, str]:
    similarity = cosine_similarity(user.get('embedding', []), event.get('embedding', []))
    categories = user.get('interests_json', {}).get('topics', [])
    event_categories = event.get('category_json', {}).get('categories', [])
    category_overlap = len(set(map(str.lower, categories)) & set(map(str.lower, event_categories)))
    reputation_boost = 0.15 if event.get('organizer') in {'Fishburners', 'Stone & Chalk', 'UTS'} else 0.0
    quality_score = float(event.get('quality_score', 0)) / 10
    score = round(similarity + category_overlap * 0.2 + reputation_boost + quality_score, 4)
    reason = f"Recommended because this matches your interests in {', '.join(categories[:3]) or user.get('city', 'local events')} and fits {event.get('city', 'your city')} event discovery."
    return score, reason


def format_digest(recommendations: list[dict[str, Any]]) -> str:
    lines = [f'🦊 Nixie found {len(recommendations)} events for you this week:']
    for index, item in enumerate(recommendations, start=1):
        lines.append(
            f"{index}. {item['title']}\n📍 {item.get('venue_name', 'Venue TBC')}, {item['city']}\n🗓 {item['start_time']}\n🎯 Why: {item['reason']}\n🔗 {item['url']}"
        )
    lines.append('Reply 1 to save, MORE AI to refine, STOP to unsubscribe.')
    return '\n\n'.join(lines)
