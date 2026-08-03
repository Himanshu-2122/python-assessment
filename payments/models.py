from django.db import models
from orders.models import Order


class Payment(models.Model):
    
    class PaymentType(models.TextChoices):
        CASH = "Cash", "Cash"
        CARD = "Card", "Card"

    class PaymentStatus(models.TextChoices):
        COMPLETED = "Completed", "Completed"
        REFUNDED = "Refunded", "Refunded"

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="payments",
    )

    payment_date = models.DateField()

    amount_due = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    tips = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    total_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    payment_type = models.CharField(
        max_length=20,
        choices=PaymentType.choices,
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
    )

    def __str__(self):
        return f"Payment #{self.id}"

    