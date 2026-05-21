from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date
from typing import Any


class EventConnector(ABC):
    source: str

    @abstractmethod
    async def fetch_events(self, city: str, start_date: date, end_date: date) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def normalize_event(self, raw_event: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    def validate_event(self, event: dict[str, Any]) -> bool:
        required = ['source', 'source_event_id', 'title', 'start_time', 'city', 'url']
        return all(event.get(field) for field in required)
