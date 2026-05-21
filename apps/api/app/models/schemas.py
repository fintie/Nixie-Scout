from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class SignupRequest(BaseModel):
    phoneNumber: str = Field(..., min_length=8)
    city: str
    rawInterestText: str
    whatsappOptIn: bool = True
    radiusKm: int = 25
    notificationFrequency: Literal['DAILY', 'WEEKLY'] = 'DAILY'


class InterestUpdateRequest(BaseModel):
    rawInterestText: str


class EventImportRequest(BaseModel):
    url: str
    source: str = 'manual-url'


class RecommendationRunRequest(BaseModel):
    userId: str | None = None


class AdminSendTestRequest(BaseModel):
    userId: str
    message: str


class UserResponse(BaseModel):
    id: str
    phoneNumber: str
    city: str
    rawInterestText: str
    status: str
    createdAt: datetime


class EventResponse(BaseModel):
    id: str
    title: str
    source: str
    city: str
    startTime: datetime
    url: str
    qualityScore: float
    categoryJson: Any


class RecommendationResponse(BaseModel):
    eventId: str
    title: str
    score: float
    reason: str
    startTime: datetime
    url: str
