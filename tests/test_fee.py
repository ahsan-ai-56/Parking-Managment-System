from parking.fee import calculate_fee, BikeFee, FeeRule

import pytest


def test_bike_rule_class():
    assert BikeFee().calculate(2) == 40


def test_base_rule_is_abstract():
    with pytest.raises(NotImplementedError):
        FeeRule().calculate(1)

def test_minimum_one_hour():
    assert calculate_fee("car", 0.1) == 50


def test_round_up():
    assert calculate_fee("car", 1.2) == 100


def test_bike_rate():
    assert calculate_fee("bike", 2) == 40

def test_daily_cap():
    assert calculate_fee("car", 8) == 300


def test_overstay_penalty():
    assert calculate_fee("car", 25) == 550

