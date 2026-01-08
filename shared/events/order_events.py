from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class OrderCreatedEvent:
    order_id: UUID
    user_id: UUID
    total_amount: float
    created_at: datetime

    def to_dict(self) -> dict:
        return {
            "event_type": "ORDER_CREATED",
            "order_id": str(self.order_id),
            "user_id": str(self.user_id),
            "total_amount": float(self.total_amount),
            "created_at": self.created_at.isoformat(),
        }
