from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.db import transaction

from .models import Order
from .serializers import CreateOrderSerializer
from .kafka_producer import publish_event
from django.conf import settings

from shared.events.order_events import OrderCreatedEvent


class CreateOrderView(APIView):

    def post(self, request):
        serializer = CreateOrderSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Wrap DB write in atomic transaction
        with transaction.atomic():
            order = Order.objects.create(
                user_id=serializer.validated_data["user_id"],
                total_amount=serializer.validated_data["total_amount"],
            )

            # Prepare event
            event = OrderCreatedEvent(
                order_id=order.id,
                user_id=order.user_id,
                total_amount=order.total_amount,
                created_at=order.created_at,
            )

            # Publish ONLY after commit succeeds
            transaction.on_commit(
                lambda: publish_event(
                    settings.KAFKA_ORDER_TOPIC,
                    event.to_dict(),
                )
            )

        return Response(
            {
                "order_id": str(order.id),
                "status": order.status,
            },
            status=status.HTTP_201_CREATED,
        )
