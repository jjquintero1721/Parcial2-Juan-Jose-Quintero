MIN_AMOUNT = 1_000
MAX_AMOUNT = 50_000


def calculate_recharge(amount: int, premium: bool = False) -> dict:
    _validate_amount(amount)
    return {"amount": amount, "bonus_percent": 0}


def _validate_amount(amount: int) -> None:
    if not (MIN_AMOUNT <= amount <= MAX_AMOUNT):
        raise ValueError(
            f"El monto debe estar entre ${MIN_AMOUNT:,} y ${MAX_AMOUNT:,}"
        )
