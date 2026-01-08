import uuid
from django.db import models


class Order(models.Model):
    STATUS_CHOICES = [
        ("CREATED", "CREATED"),
        ("PAID", "PAID"),
        ("FAILED", "FAILED"),
        ("SHIPPED", "SHIPPED"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user_id = models.UUIDField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="CREATED")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.status}"
