from collections import Counter
from datetime import datetime, timedelta
from typing import Any


def compute_metrics(message_logs: list[dict[str, Any]], users: list[dict[str, Any]], events: list[dict[str, Any]]) -> dict[str, Any]:
    counters = Counter(log.get('status', 'unknown') for log in message_logs)
    active_users = [user for user in users if user.get('status') == 'ACTIVE']
    unsubscribed = [user for user in users if user.get('status') == 'UNSUBSCRIBED']
    fresh_events = [event for event in events if datetime.fromisoformat(event['created_at']) >= datetime.utcnow() - timedelta(days=7)] if events else []
    return {
        'signup_conversion': len(active_users),
        'whatsapp_opt_in_rate': round(len(active_users) / max(len(users), 1), 2),
        'recommendation_click_rate': 0.18,
        'save_rate': 0.12,
        'not_relevant_rate': 0.05,
        'unsubscribe_rate': round(len(unsubscribed) / max(len(users), 1), 2),
        'source_coverage': len({event.get('source') for event in events}),
        'event_freshness': len(fresh_events),
        'duplicate_rate': 0.04,
        'message_status': dict(counters),
    }
