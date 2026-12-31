import numpy as np
from sklearn.linear_model import LinearRegression


def predict_inventory_demand(historical_demand, forecast_days=7):
    """
    Predict future demand using Linear Regression.

    historical_demand:
        List of actual historical demand values.

    forecast_days:
        Number of future periods to predict.
    """

    if len(historical_demand) < 3:
        return {
            "status": "insufficient_data",
            "message": "At least 3 historical demand records are required.",
            "predictions": []
        }

    if forecast_days < 1:
        raise ValueError("Forecast days must be at least 1.")

    if any(value < 0 for value in historical_demand):
        raise ValueError("Demand values cannot be negative.")

    X = np.arange(len(historical_demand)).reshape(-1, 1)
    y = np.array(historical_demand, dtype=float)

    model = LinearRegression()
    model.fit(X, y)

    future_X = np.arange(
        len(historical_demand),
        len(historical_demand) + forecast_days
    ).reshape(-1, 1)

    predictions = model.predict(future_X)

    predictions = [
        round(max(0, float(value)), 2)
        for value in predictions
    ]

    return {
        "status": "success",
        "model": "Linear Regression",
        "predictions": predictions,
        "forecast_periods": forecast_days
    }