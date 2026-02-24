from rest_framework import serializers
from .models import OrderItem

class ProducerOrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    order_status = serializers.CharField(source="order.status", read_only=True)
    order_created_at = serializers.DateTimeField(source="order.created_at", read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            "order_id",
            "order_status",
            "order_created_at",
            "product_name",
            "quantity",
        ]