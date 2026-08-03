from datetime import datetime

from django.core.management.base import BaseCommand

from menu.models import MenuType, Category, Menu
from orders.models import Order, OrderItem
from orders.restaurant_data import (
    MENU_TYPES,
    CATEGORIES,
    MENU_ITEMS,
    ORDERS,
    ORDER_ITEMS,
    PAYMENTS,
)
from payments.models import Payment


class Command(BaseCommand):
    help = "Seed Restaurant Data"

    def handle(self, *args, **kwargs):

        # -----------------------------
        # Create Menu Types
        # -----------------------------
        self.stdout.write("Creating Menu Types...")

        for menu_type in MENU_TYPES:
            MenuType.objects.get_or_create(name=menu_type)

        # -----------------------------
        # Create Categories
        # -----------------------------
        self.stdout.write("Creating Categories...")

        for category in CATEGORIES:
            category_menu_type = MenuType.objects.get(
                name=category["menu_type"]
            )

            Category.objects.get_or_create(
                name=category["name"],
                menu_type=category_menu_type,
            )

        # -----------------------------
        # Create Menu Items
        # -----------------------------
        self.stdout.write("Creating Menu Items...")

        for item in MENU_ITEMS:
            category = Category.objects.get(
                name=item["category"]
            )

            Menu.objects.get_or_create(
                item_name=item["item_name"],
                defaults={
                    "category": category,
                    "has_size": item["has_size"],
                    "regular_price": item["regular_price"],
                    "small_price": item["small_price"],
                    "large_price": item["large_price"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Menu Data Imported Successfully!")
        )

        # -----------------------------
        # Create Orders
        # -----------------------------
        self.stdout.write("Creating Orders...")

        for order in ORDERS:
            Order.objects.get_or_create(
                id=order["id"],
                defaults={
                    "order_date": datetime.strptime(
                        order["order_date"],
                        "%Y-%m-%d",
                    ).date(),
                    "status": order["status"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Orders Imported Successfully!")
        )

        # -----------------------------
        # Create Order Items
        # -----------------------------
        self.stdout.write("Creating Order Items...")

        for item in ORDER_ITEMS:
            order = Order.objects.get(
                id=item["order_id"]
            )

            menu = Menu.objects.get(
                item_name=item["menu_item"]
            )

            OrderItem.objects.get_or_create(
                order=order,
                menu=menu,
                price=item["price"],
                qty=item["qty"],
                total=item["total"],
                defaults={
                    "size": item["size"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Order Items Imported Successfully!")
        )

        self.stdout.write(
            self.style.SUCCESS("Database Seeded Successfully!")
        )

        self.stdout.write("Creating Payments...")

        for payment in PAYMENTS:
            order = Order.objects.get(
                id=payment["order_id"]
            )

            Payment.objects.get_or_create(
                id=payment["payment_id"],
                defaults={
                    "order": order,
                    "payment_date": datetime.strptime(
                        payment["payment_date"],
                        "%Y-%m-%d",
                    ).date(),
                    "amount_due": payment["amount_due"],
                    "tips": payment["tips"],
                    "discount": payment["discount"],
                    "total_paid": payment["total_paid"],
                    "payment_type": payment["payment_type"],
                    "payment_status": payment["payment_status"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Payments Imported Successfully!")
        )