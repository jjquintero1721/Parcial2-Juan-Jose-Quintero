MIN_AMOUNT = 1_000
MAX_AMOUNT = 50_000
BONUS_10_THRESHOLD = 10_000
BONUS_25_THRESHOLD = 30_000
BONUS_10_PERCENT = 10
BONUS_25_PERCENT = 25
PREMIUM_EXTRA = 5


def calculate_recharge(amount: int, premium: bool = False) -> dict:
    _validate_amount(amount)
    bonus = _calculate_bonus(amount, premium)
    return {"amount": amount, "bonus_percent": bonus}


def _validate_amount(amount: int) -> None:
    if not (MIN_AMOUNT <= amount <= MAX_AMOUNT):
        raise ValueError(
            f"El monto debe estar entre ${MIN_AMOUNT:,} y ${MAX_AMOUNT:,}"
        )


def _calculate_bonus(amount: int, premium: bool) -> int:
    if amount >= BONUS_25_THRESHOLD:
        bonus = BONUS_25_PERCENT
    elif amount >= BONUS_10_THRESHOLD:
        bonus = BONUS_10_PERCENT
    else:
        bonus = 0

    if premium:
        bonus += PREMIUM_EXTRA

    return bonus
