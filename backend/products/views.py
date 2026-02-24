from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from accounts.models import ProducerProfile
from .serializers import ProductCreateSerializer


def health(request):
    return JsonResponse({"status": "ok"})


@api_view(["POST"])
def create_product(request):
    """
    TC-003: Producer creates a new product listing.
    Temporary: producer identified by X-PRODUCER-ID header.
    """
    producer_id = request.headers.get("X-PRODUCER-ID")
    if not producer_id:
        return Response({"error": "Missing X-PRODUCER-ID header"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        producer = ProducerProfile.objects.get(id=producer_id)
    except ProducerProfile.DoesNotExist:
        return Response({"error": "Producer not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProductCreateSerializer(data=request.data)
    if serializer.is_valid():
        product = serializer.save(producer=producer)
        return Response(ProductCreateSerializer(product).data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
