from inventory_prediction import predict_inventory_demand

result = predict_inventory_demand(
    historical_demand=[10, 12, 14, 16, 18],
    forecast_days=7
)

print("AI Inventory Prediction")
print("----------------------")
print(result)