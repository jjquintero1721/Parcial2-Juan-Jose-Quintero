import pytest
from recargaya.recharge import calculate_recharge


def test_amount_below_minimum_raises_error():
    with pytest.raises(ValueError, match="monto"):
        calculate_recharge(amount=999)


def test_amount_above_maximum_raises_error():
    with pytest.raises(ValueError, match="monto"):
        calculate_recharge(amount=50_001)


def test_valid_amount_returns_result():
    result = calculate_recharge(amount=1_000)
    assert result["amount"] == 1_000


def test_amount_10000_gets_10_percent_bonus():
    result = calculate_recharge(amount=10_000)
    assert result["bonus_percent"] == 10


def test_amount_below_10000_gets_no_bonus():
    result = calculate_recharge(amount=9_999)
    assert result["bonus_percent"] == 0


def test_amount_30000_gets_25_percent_bonus():
    result = calculate_recharge(amount=30_000)
    assert result["bonus_percent"] == 25


def test_amount_29999_gets_10_percent_bonus():
    result = calculate_recharge(amount=29_999)
    assert result["bonus_percent"] == 10
