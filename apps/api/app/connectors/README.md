# Connector notes

Initial connectors included in this MVP:
- Luma
- Eventbrite
- Humanitix
- Ticketmaster
- Bandsintown
- Meetup
- Manual URL import
- Generic RSS/page connector

Production hardening to add next:
- per-source retry/backoff adapters
- robots.txt and terms-aware fetch rules
- source-specific pagination
- persistent source health tracking in Redis/Postgres
- API client implementations for authenticated providers
