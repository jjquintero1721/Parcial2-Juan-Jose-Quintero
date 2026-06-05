MIN_AMOUNT = 1_000
MAX_AMOUNT = 50_000

BONUS_TIERS = [
    (30_000, 25),
    (10_000, 10),
]
PREMIUM_EXTRA = 5


def calculate_recharge(amount: int, premium: bool = False) -> dict:
    _validate_amount(amount)
    bonus = _base_bonus(amount)
    if premium:
        bonus += PREMIUM_EXTRA
    return {"amount": amount, "bonus_percent": bonus}


def _validate_amount(amount: int) -> None:
    if not (MIN_AMOUNT <= amount <= MAX_AMOUNT):
        raise ValueError(
            f"El monto debe estar entre ${MIN_AMOUNT:,} y ${MAX_AMOUNT:,}"
        )


def _base_bonus(amount: int) -> int:
    for threshold, percent in BONUS_TIERS:
        if amount >= threshold:
            return percent
    return 0
