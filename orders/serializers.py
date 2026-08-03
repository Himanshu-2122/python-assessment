from rest_framework import serializers

from orders.models import Order, OrderItem
from payments.models import Payment
from menu.models import Menu


class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = [
            "id",
            "item_name",
            "regular_price",
            "small_price",
            "large_price",
        ]


class OrderItemSerializer(serializers.ModelSerializer):
    menu = MenuSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            "id",
            "menu",
            "size",
            "price",
            "qty",
            "total",
        ]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "id",
            "payment_date",
            "amount_due",
            "tips",
            "discount",
            "total_paid",
            "payment_type",
            "payment_status",
        ]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "order_date",
            "status",
            "items",
            "payments",
        ]