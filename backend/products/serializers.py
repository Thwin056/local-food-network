from rest_framework import serializers
from .models import Product

class ProductCreateSerializer(serializers.ModelSerializer):

    def validate_price(self, value):
        # value is a Decimal
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_stock_qty(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value.strip()

    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "stock_qty", "is_available", "created_at"]
        read_only_fields = ["id", "created_at"]