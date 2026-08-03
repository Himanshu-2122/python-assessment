from django.db import models
from menu.models import Menu


class Order(models.Model):
    class Status(models.TextChoices):
        COMPLETED = "Completed", "Completed"
        PENDING = "Pending", "Pending"
        CANCELLED = "Cancelled", "Cancelled"

    order_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.COMPLETED,
    )

    class Meta:
        ordering = ["-order_date", "id"]

    def __str__(self):
        return f"Order #{self.id}"


class OrderItem(models.Model):

    class Size(models.TextChoices):
        SMALL = "Small", "Small"
        LARGE = "Large", "Large"

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )

    menu = models.ForeignKey(
        Menu,
        on_delete=models.PROTECT,
        related_name="order_items",
    )

    size = models.CharField(
        max_length=10,
        choices=Size.choices,
        null=True,
        blank=True,
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    qty = models.PositiveIntegerField()

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    def __str__(self):
        return f"{self.menu.item_name} x {self.qty}"