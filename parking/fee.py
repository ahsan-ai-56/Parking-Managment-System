import math

RATES = {"bike": 20, "car": 50, "truck": 100}
DAILY_CAP = {"bike": 150, "car": 300, "truck": 600}   # ek din ka zyada se zyada
OVERSTAY_HOURS = 24
OVERSTAY_PENALTY = 200


def calculate_fee(vehicle_type, hours):
    billed_hours = max(1, math.ceil(hours))
    rate = RATES[vehicle_type]
    cap = DAILY_CAP[vehicle_type]
    full_days = billed_hours // 24
    leftover = billed_hours % 24
    fee = full_days * cap + min(leftover * rate, cap)
    if billed_hours > OVERSTAY_HOURS:
        fee += OVERSTAY_PENALTY
    return fee