import os
import django
import csv

from django.db.models import Sum

# Connect to Django project
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from core.models import OrderItem

# Get customer demand from ERP database
demand_data = (
    OrderItem.objects
    .exclude(order__status="Cancelled")
    .values(
        "order__order_date",
        "product__product_name"
    )
    .annotate(total_demand=Sum("quantity"))
    .order_by("order__order_date")
)

# Export data to CSV
with open("inventory_demand.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Order Date",
        "Product Name",
        "Demand Quantity"
    ])

    for item in demand_data:
        writer.writerow([
            item["order__order_date"],
            item["product__product_name"],
            item["total_demand"]
        ])

print("ERP demand data exported successfully!")
print("Total records:", len(demand_data))
print("File: inventory_demand.csv")