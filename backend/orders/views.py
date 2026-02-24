from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from accounts.models import ProducerProfile
from .models import OrderItem
from .serializers import ProducerOrderItemSerializer


def health(request):
    return JsonResponse({"status": "ok"})


@api_view(["GET"])
def producer_incoming_orders(request):
    """
    TC-009: Producer views incoming orders (only their items).
    Temporary: producer identified by X-PRODUCER-ID header.
    """
    producer_id = request.headers.get("X-PRODUCER-ID")
    if not producer_id:
        return Response({"error": "Missing X-PRODUCER-ID header"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        producer = ProducerProfile.objects.get(id=producer_id)
    except ProducerProfile.DoesNotExist:
        return Response({"error": "Producer not found"}, status=status.HTTP_404_NOT_FOUND)

    items = (
        OrderItem.objects
        .filter(producer=producer)
        .select_related("product", "order")
        .order_by("-order__created_at")
    )

    return Response(ProducerOrderItemSerializer(items, many=True).data)
