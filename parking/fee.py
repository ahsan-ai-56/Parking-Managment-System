import math

OVERSTAY_HOURS = 24
OVERSTAY_PENALTY = 200


class FeeRule:
    """Base class: subclasses must set rate and daily_cap."""
    rate = None
    daily_cap = None

    def calculate(self, hours):
        if self.rate is None or self.daily_cap is None:
            raise NotImplementedError("Subclass must set rate and daily_cap")
        billed_hours = max(1, math.ceil(hours))
        full_days = billed_hours // 24
        leftover = billed_hours % 24
        fee = full_days * self.daily_cap + min(leftover * self.rate, self.daily_cap)
        if billed_hours > OVERSTAY_HOURS:
            fee += OVERSTAY_PENALTY
        return fee


class BikeFee(FeeRule):
    rate = 20
    daily_cap = 150


class CarFee(FeeRule):
    rate = 50
    daily_cap = 300


class TruckFee(FeeRule):
    rate = 100
    daily_cap = 600


RULES = {"bike": BikeFee(), "car": CarFee(), "truck": TruckFee()}
RATES = {name: rule.rate for name, rule in RULES.items()}   # app.py receipt uses this


def calculate_fee(vehicle_type, hours):
    return RULES[vehicle_type].calculate(hours)