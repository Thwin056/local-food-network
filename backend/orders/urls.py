from django.urls import path
from . import views

urlpatterns = [
    path("orders/health/", views.health, name="orders-health"),
    path("producer/orders/", views.producer_incoming_orders, name="producer-incoming-orders"),
]
