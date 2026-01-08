from dataclasses import dataclass
from typing import Dict, Any
from uuid import UUID
from datetime import datetime

@dataclass
class Event:
    event_id: UUID
    event_type: str
    aggregate_id: UUID
    timestamp: datetime
    payload: Dict[str, Any]
