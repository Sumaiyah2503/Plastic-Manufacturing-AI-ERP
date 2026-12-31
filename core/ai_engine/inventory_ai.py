from datetime import timedelta
from django.utils import timezone
from django.db.models import Sum

from core.models import Inventory, InventoryMovement


def predict_inventory():

    today = timezone.localdate()
    start_date = today - timedelta(days=30)

    predictions = []

    products = Inventory.objects.all()

    for product in products:

        movements = InventoryMovement.objects.filter(
            inventory=product,
            movement_date__gte=start_date
        )

        issued = movements.filter(
            movement_type="OUT"
        ).aggregate(
            total=Sum("quantity")
        )["total"] or 0

        average_daily_usage = issued / 30

        predicted_stock = (
            product.available_quantity -
            (average_daily_usage * 7)
        )

        if issued == 0:
            risk = "Insufficient History"
            recommendation = (
                "Record stock movements to improve prediction."
            )

        elif predicted_stock <= 0:
            risk = "High Risk"
            recommendation = (
                "Review stock and plan replenishment."
            )

        elif predicted_stock <= product.minimum_stock:
            risk = "Medium Risk"
            recommendation = (
                "Plan stock replenishment soon."
            )

        else:
            risk = "Low Risk"
            recommendation = (
                "Stock is expected to remain sufficient."
            )

        predictions.append({
            "product": product,
            "current_stock": product.available_quantity,
            "average_daily_usage": round(average_daily_usage, 2),
            "predicted_stock": round(max(predicted_stock, 0), 2),
            "risk": risk,
            "recommendation": recommendation,
        })

    return predictions