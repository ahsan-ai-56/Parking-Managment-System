import math

RATES = {"bike": 20, "car": 50, "truck": 100}


def calculate_fee(vehicle_type, hours):
    billed_hours = max(1, math.ceil(hours))   # kam az kam 1 ghanta, upar round
    return billed_hours * RATES[vehicle_type]