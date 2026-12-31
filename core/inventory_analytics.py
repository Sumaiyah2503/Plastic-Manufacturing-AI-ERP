from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta

from .models import Inventory, InventoryMovement


def analyse_inventory():

    today = timezone.localdate()
    last_30_days = today - timedelta(days=30)

    results = []

    products = Inventory.objects.all()

    for product in products:

        movements = InventoryMovement.objects.filter(
            inventory=product,
            movement_date__gte=last_30_days
        )

        received = movements.filter(
            movement_type='IN'
        ).aggregate(
            total=Sum('quantity')
        )['total'] or 0

        issued = movements.filter(
            movement_type='OUT'
        ).aggregate(
            total=Sum('quantity')
        )['total'] or 0

        if product.available_quantity == 0:
            status = "Out of Stock"

        elif product.available_quantity <= product.minimum_stock:
            status = "Low Stock"

        else:
            status = "Healthy Stock"

        average_daily_usage = issued / 30

        if average_daily_usage > 0:
            estimated_days_remaining = (
                product.available_quantity / average_daily_usage
            )
        else:
            estimated_days_remaining = None

        results.append({
            'product': product,
            'received': received,
            'issued': issued,
            'average_daily_usage': round(average_daily_usage, 2),
            'estimated_days_remaining': (
                round(estimated_days_remaining, 1)
                if estimated_days_remaining is not None
                else None
            ),
            'status': status,
        })

    return results