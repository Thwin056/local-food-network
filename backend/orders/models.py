from django.db import models

class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="PENDING")

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("products.Product", on_delete=models.CASCADE)
    producer = models.ForeignKey("accounts.ProducerProfile", on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
