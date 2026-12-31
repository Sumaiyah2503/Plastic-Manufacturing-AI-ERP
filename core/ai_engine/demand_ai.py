from datetime import timedelta
from django.utils import timezone
from django.db.models import Sum

from core.models import CustomerOrder, OrderItem


def predict_demand():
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

        average_daily_demand = total_demand / 30
        predicted_demand = average_daily_demand * 7

        predictions.append({
            "product_name": product_name,
            "total_demand": total_demand,
            "average_daily_demand": round(average_daily_demand, 2),
            "predicted_demand": round(predicted_demand, 2),
        })

    return predictions