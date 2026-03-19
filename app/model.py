def predict(data):
    # Simple dummy ML logic
    # Takes input dictionary and returns sum of values

    try:
        return sum(data.values())
    except Exception:
        return "Invalid input"
