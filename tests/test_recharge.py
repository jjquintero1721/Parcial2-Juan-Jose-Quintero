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


def test_premium_user_with_no_base_bonus_gets_5_percent():
    result = calculate_recharge(amount=5_000, premium=True)
    assert result["bonus_percent"] == 5


def test_premium_user_with_10_percent_bonus_gets_15_percent():
    result = calculate_recharge(amount=10_000, premium=True)
    assert result["bonus_percent"] == 15


def test_premium_user_with_25_percent_bonus_gets_30_percent():
    result = calculate_recharge(amount=30_000, premium=True)
    assert result["bonus_percent"] == 30


def test_non_premium_user_gets_no_extra_bonus():
    result = calculate_recharge(amount=10_000, premium=False)
    assert result["bonus_percent"] == 10
