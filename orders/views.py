from rest_framework import generics

from orders.models import Order
from orders.serializers import OrderSerializer


class OrderListAPIView(generics.ListAPIView):
    serializer_class = OrderSerializer

    queryset = (
    Order.objects
    .prefetch_related(
        "items__menu",
        "payments",
    )
    .order_by("-order_date")
)