# Nixie Scout

Nixie Scout is an Australia-focused AI event discovery and WhatsApp subscription MVP. Users tell Nixie what they care about, Nixie collects events from multiple sources, enriches and scores them, then sends a concise WhatsApp digest.

## Stack
- Frontend: Next.js 14 + Tailwind CSS
- Backend: FastAPI + SQLAlchemy
- Database: PostgreSQL + pgvector-ready Prisma schema
- Queue: Redis
- Messaging: WhatsApp Cloud API abstraction
- LLM abstraction: OpenAI-compatible API layer
- Admin: Next.js admin dashboard skeleton

## Product coverage
Implemented in this MVP:
- landing page with signup form
- privacy policy page
- admin dashboard skeleton
- users and events schemas
- connector interface and sample connectors
- event deduplication
- lightweight enrichment abstraction
- recommendation engine with explanation text
- WhatsApp welcome, digest formatting and inbound command parsing
- seed data for Sydney
- local Docker setup

## Project structure
- `apps/web`: marketing site, signup route proxy, admin skeleton
- `apps/api`: FastAPI backend, connectors, matching, messaging, metrics, seed script
- `prisma/schema.prisma`: canonical database schema with pgvector fields
- `packages/shared`: shared product metadata

## Key endpoints
- `POST /api/signup`
- `POST /api/users/{id}/interests`
- `GET /api/events`
- `POST /api/events/import`
- `POST /api/recommendations/run`
- `GET /api/recommendations/{userId}`
- `POST /api/whatsapp/webhook`
- `POST /api/admin/send-test`
- `POST /api/unsubscribe`
- `DELETE /api/users/{userId}`
- `GET /api/admin/metrics`

## Run locally without Docker
1. Copy `.env.example` to `.env` if you want to edit values.
2. Create a Python virtualenv and install API deps:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r apps/api/requirements.txt
   ```
3. Install JS deps:
   ```bash
   npm install
   ```
4. Start the API:
   ```bash
   source .venv/bin/activate
   cd apps/api && uvicorn app.main:app --reload --port 8000
   ```
5. In a second terminal, start the web app:
   ```bash
   npm run dev:web
   ```
6. Open:
   - Web: http://localhost:3000
   - API docs: http://localhost:8000/docs
7. Verify WhatsApp webhook locally:
   ```bash
   curl "http://localhost:8000/api/whatsapp/webhook?hub.mode=subscribe&hub.verify_token=nixie-verify-token&hub.challenge=challenge-ok"
   ```
8. Seed local data if needed:
   ```bash
   source .venv/bin/activate
   cd apps/api && python -m app.seed
   ```
9. Trigger recommendations:
   ```bash
   curl -X POST http://localhost:8000/api/recommendations/run
   ```

## Run with Docker
1. Copy `.env.example` to `.env` if you want to edit values.
2. Start services:
   ```bash
   docker compose up --build
   ```
3. Seed the API container if needed:
   ```bash
   docker compose exec api python -m app.seed
   ```

## GitHub Pages
The repo can publish the marketing frontend as a static GitHub Pages site.

Important limitation:
- GitHub Pages only hosts the static frontend.
- Signup and WhatsApp onboarding remain demo-only there until the FastAPI backend is deployed somewhere public.

To build the static export locally:
```bash
GITHUB_PAGES=true NEXT_PUBLIC_GITHUB_PAGES=true npm --workspace apps/web run build
```
The exported static site will be written to:
- `apps/web/out`

## Example recommendation message
```text
🦊 Nixie found 3 events for you this week:
1. AI Founder Breakfast at UTS
📍 UTS Building 11, Sydney
🗓 Fri 22 May 09:00 AM
🎯 Why: Recommended because this matches your interests in AI, Startup, Web3 and fits Sydney event discovery.
🔗 https://lu.ma/uts-ai-founder-breakfast

Reply 1 to save, MORE AI to refine, STOP to unsubscribe.
```

## Connector notes
Each connector is structured around:
- `fetch_events(city, start_date, end_date)`
- `normalize_event(raw_event)`
- `validate_event(event)`

Production connectors should add:
- source-specific auth and rate limiting
- backoff + retries
- robots.txt and terms-aware fetching
- persistent source health logging
- canonical URL resolution

## Compliance
- WhatsApp opt-in is explicit on signup
- unsubscribe supported via API and STOP command
- user deletion endpoint included
- privacy page included
- no scraping behind login is part of the documented policy
- source attribution preserved on events
- message logs provide an audit trail foundation

## Next recommended upgrades
- replace static connectors with real provider clients
- persist pgvector embeddings through SQLAlchemy or Prisma client layer
- add Redis job workers for scheduled crawls and digests
- add admin auth and row-level moderation actions
- connect real WhatsApp Cloud API templates and delivery receipts
- add analytics dashboard and click tracking
