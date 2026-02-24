from django.urls import path
from . import views

urlpatterns = [
    path("products/health/", views.health, name="products-health"),
    path("products/", views.create_product, name="create-product"),
]
