from __future__ import annotations

from typing import Any

import httpx

from app.core.config import settings


class WhatsAppService:
    def __init__(self) -> None:
        self.base_url = 'https://graph.facebook.com/v20.0'

    def _can_send_live(self) -> bool:
        return bool(settings.whatsapp_access_token and settings.whatsapp_phone_number_id)

    def _send_text(self, phone_number: str, message: str) -> dict[str, Any]:
        if not self._can_send_live():
            return {
                'status': 'queued',
                'phone_number': phone_number,
                'message': message,
                'provider': 'whatsapp-cloud-api',
                'mode': 'mock',
                'phone_number_id': settings.whatsapp_phone_number_id,
            }

        response = httpx.post(
            f'{self.base_url}/{settings.whatsapp_phone_number_id}/messages',
            headers={
                'Authorization': f'Bearer {settings.whatsapp_access_token}',
                'Content-Type': 'application/json',
            },
            json={
                'messaging_product': 'whatsapp',
                'to': phone_number,
                'type': 'text',
                'text': {'body': message},
            },
            timeout=20,
        )
        response.raise_for_status()
        payload = response.json()
        return {
            'status': 'sent',
            'phone_number': phone_number,
            'message': message,
            'provider': 'whatsapp-cloud-api',
            'mode': 'live',
            'phone_number_id': settings.whatsapp_phone_number_id,
            'provider_response': payload,
        }

    def send_welcome(self, phone_number: str) -> dict[str, Any]:
        return self._send_text(
            phone_number,
            'Welcome to Nixie Scout. Reply with MORE AI, CHANGE CITY or STOP anytime.',
        )

    def send_digest(self, phone_number: str, message: str) -> dict[str, Any]:
        return self._send_text(phone_number, message)

    def verify_webhook(self, mode: str, token: str, challenge: str) -> str | None:
        if mode == 'subscribe' and token == settings.whatsapp_verify_token:
            return challenge
        return None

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
