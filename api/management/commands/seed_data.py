from decimal import Decimal
from django.core.management.base import BaseCommand
from api.models import Customer, Order


class Command(BaseCommand):
    help = "Seed the database with sample customers and orders"

    def handle(self, *args, **options):
        Order.objects.all().delete()
        Customer.objects.all().delete()

        customers = [
            Customer(first_name="Alice", surname="Smith", email="alice@example.com", status="active"),
            Customer(first_name="Bob", surname="Jones", email="bob@example.com", status="active"),
            Customer(first_name="Charlie", surname="Brown", email="charlie@example.com", status="archived"),
            Customer(first_name="Diana", surname="Taylor", email="diana@example.com", status="suspended"),
            Customer(first_name="Eve", surname="Wilson", email="eve@example.com", status="active"),
        ]

        Customer.objects.bulk_create(customers)

        alice = Customer.objects.get(email="alice@example.com")
        bob = Customer.objects.get(email="bob@example.com")
        charlie = Customer.objects.get(email="charlie@example.com")
        diana = Customer.objects.get(email="diana@example.com")
        eve = Customer.objects.get(email="eve@example.com")

        orders = [
            Order(customer=alice, product_name="Laptop", quantity=1, unit_price=Decimal("899.99")),
            Order(customer=alice, product_name="Mouse", quantity=2, unit_price=Decimal("24.50")),
            Order(customer=bob, product_name="Keyboard", quantity=1, unit_price=Decimal("79.99")),
            Order(customer=bob, product_name="Monitor", quantity=2, unit_price=Decimal("199.99")),
            Order(customer=charlie, product_name="Desk Lamp", quantity=1, unit_price=Decimal("35.00")),
            Order(customer=eve, product_name="USB Cable", quantity=3, unit_price=Decimal("9.99")),
            Order(customer=eve, product_name="Headphones", quantity=1, unit_price=Decimal("149.99")),
        ]

        Order.objects.bulk_create(orders)

        self.stdout.write(self.style.SUCCESS("Sample data loaded successfully."))