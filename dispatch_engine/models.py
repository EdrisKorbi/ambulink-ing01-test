"""Data model: Ambulance, EmergencyCall, Assignment."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Ambulance:
    id: str
    x: float
    y: float
    available_at: float = 0.0  # minute at which it becomes free again


@dataclass
class EmergencyCall:
    id: str
    x: float
    y: float
    time: float   # minute at which the call comes in
    priority: int  # 1 = highest priority (e.g. cardiac arrest), 3 = lowest


@dataclass
class Assignment:
    call_id: str
    ambulance_id: Optional[str]
    distance_km: Optional[float]
    eta_minutes: Optional[float]
