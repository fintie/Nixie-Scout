from difflib import SequenceMatcher


def is_duplicate(existing: dict, incoming: dict) -> bool:
    if existing.get('source') == incoming.get('source') and existing.get('source_event_id') == incoming.get('source_event_id'):
        return True
    if existing.get('url') and existing.get('url') == incoming.get('url'):
        return True

    same_time = existing.get('start_time') == incoming.get('start_time')
    same_venue = (existing.get('venue_name') or '').lower() == (incoming.get('venue_name') or '').lower()
    similarity = SequenceMatcher(None, existing.get('title', '').lower(), incoming.get('title', '').lower()).ratio()
    return same_time and same_venue and similarity > 0.88
