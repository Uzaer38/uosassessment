import csv
import os
import sys
from decimal import Decimal

import django

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "uosassessment.settings")
django.setup()

from api.models import Customer  # noqa: E402


def export_active_customers():
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "active_customers.csv")

    customers = Customer.objects.prefetch_related("orders").filter(status="active")

    rows = []

    for customer in customers:
        for order in customer.orders.all():
            total_order_value = Decimal(order.quantity) * order.unit_price

            rows.append({
                "customer_id": customer.id,
                "full_name": f"{customer.first_name} {customer.surname}",
                "email": customer.email,
                "order_id": order.id,
                "product_name": order.product_name,
                "quantity": order.quantity,
                "unit_price": str(order.unit_price),
                "total_order_value": str(total_order_value),
            })

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = [
            "customer_id",
            "full_name",
            "email",
            "order_id",
            "product_name",
            "quantity",
            "unit_price",
            "total_order_value",
        ]

        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Export complete: {output_file}")


if __name__ == "__main__":
    export_active_customers()