from __future__ import annotations

from typing import Any

from app.core.config import settings


class WhatsAppService:
    def send_welcome(self, phone_number: str) -> dict[str, Any]:
        return {
            'status': 'queued',
            'phone_number': phone_number,
            'message': 'Welcome to Nixie Scout. Reply with MORE AI, CHANGE CITY or STOP anytime.'
        }

    def send_digest(self, phone_number: str, message: str) -> dict[str, Any]:
        return {
            'status': 'queued',
            'phone_number': phone_number,
            'message': message,
            'provider': 'whatsapp-cloud-api',
            'phone_number_id': settings.whatsapp_phone_number_id,
        }

    def parse_command(self, text: str) -> dict[str, str]:
        upper = text.strip().upper()
        if upper in {'SAVE', 'PAUSE', 'RESUME', 'STOP'}:
            return {'command': upper}
        if upper.startswith('MORE '):
            return {'command': 'MORE_LIKE_THIS', 'value': text[5:].strip()}
        if upper.startswith('LESS '):
            return {'command': 'LESS_LIKE_THIS', 'value': text[5:].strip()}
        if upper.startswith('CHANGE CITY'):
            return {'command': 'CHANGE_CITY', 'value': text.replace('CHANGE CITY', '').strip()}
        if upper.startswith('CHANGE INTERESTS'):
            return {'command': 'CHANGE_INTERESTS', 'value': text.replace('CHANGE INTERESTS', '').strip()}
        return {'command': 'UNKNOWN'}
