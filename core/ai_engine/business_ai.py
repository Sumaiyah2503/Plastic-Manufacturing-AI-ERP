from .inventory_ai import predict_inventory
from .demand_ai import predict_demand
from .production_ai import predict_production


def generate_business_insights():

    insights = []

    # 1. Inventory Insights
    inventory_data = predict_inventory()

    for item in inventory_data:

        if item["risk"] == "High Risk":
            insights.append({
                "title": "Critical Stock Alert",
                "product": item["product"].product_name,
                "message": "Stock may become insufficient. Review replenishment plans.",
                "priority": "High",
            })

        elif item["risk"] == "Medium Risk":
            insights.append({
                "title": "Stock Warning",
                "product": item["product"].product_name,
                "message": "Stock may approach the minimum level. Plan replenishment.",
                "priority": "Medium",
            })

    # 2. Demand Insights
    demand_data = predict_demand()

    for item in demand_data:

        if item["total_demand"] > 0:
            insights.append({
                "title": "Customer Demand Analysis",
                "product": item["product_name"],
                "message": (
                    f"Recorded demand is {item['total_demand']} units "
                    f"in the last 30 days. Estimated 7-day demand is "
                    f"{item['predicted_demand']} units."
                ),
                "priority": "Information",
            })

    # 3. Production Insights
    production_data = predict_production()

    for item in production_data:

        if item["estimated_production"] > 0:
            insights.append({
                "title": "Production Planning",
                "product": item["product_name"],
                "message": (
                    f"Estimated additional production requirement: "
                    f"{item['estimated_production']} units."
                ),
                "priority": "Medium",
            })

    if not insights:
        insights.append({
            "title": "No Major Insights",
            "product": "All Products",
            "message": (
                "No significant alerts were identified "
                "from the currently available records."
            ),
            "priority": "Information",
        })

    return insights