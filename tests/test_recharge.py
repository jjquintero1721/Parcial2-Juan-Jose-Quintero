import pytest
from recargaya.recharge import calculate_recharge


def test_amount_below_minimum_raises_error():
    with pytest.raises(ValueError, match="monto"):
        calculate_recharge(amount=999)
