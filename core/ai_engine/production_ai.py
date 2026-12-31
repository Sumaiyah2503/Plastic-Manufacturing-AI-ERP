from datetime import timedelta
from django.utils import timezone
from django.db.models import Sum

from core.models import Production, OrderItem


def predict_production():
    today = timezone.localdate()
    start_date = today - timedelta(days=30)

    predictions = []

    products = OrderItem.objects.values(
        "product_id",
        "product__product_name"
    ).distinct()

    for item in products:
        product_id = item["product_id"]
        product_name = item["product__product_name"]

        total_demand = OrderItem.objects.filter(
            product_id=product_id,
            order__order_date__gte=start_date,
            order__order_date__lte=today
        ).exclude(
            order__status="Cancelled"
        ).aggregate(
            total=Sum("quantity")
        )["total"] or 0

        total_produced = Production.objects.filter(
            product_name=product_name,
            production_date__gte=start_date,
            production_date__lte=today,
            status="Completed"
        ).aggregate(
            total=Sum("production_quantity")
        )["total"] or 0

        estimated_production = max(
            total_demand - total_produced, 0
        )

        predictions.append({
            "product_name": product_name,
            "total_demand": total_demand,
            "total_produced": total_produced,
            "estimated_production": estimated_production,
        })

    return predictions