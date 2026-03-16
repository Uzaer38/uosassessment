from django.shortcuts import render
from django.http import JsonResponse
from .models import Customer


def get_customer(request, customer_id):
    try:
        customer = Customer.objects.prefetch_related("orders").get(id=customer_id)
    except Customer.DoesNotExist:
        return JsonResponse({"error": "Customer not found"}, status=404)

    orders_data = []
    for order in customer.orders.all():
        orders_data.append({
            "id": order.id,
            "product_name": order.product_name,
            "quantity": order.quantity,
            "unit_price": str(order.unit_price),
        })

    data = {
        "id": customer.id,
        "first_name": customer.first_name,
        "surname": customer.surname,
        "email": customer.email,
        "status": customer.status,
        "orders": orders_data,
    }

    return JsonResponse(data)
