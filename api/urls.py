from django.urls import path
from .views import get_customer

urlpatterns = [
    path("customers/<int:customer_id>/", get_customer, name="get_customer"),
]