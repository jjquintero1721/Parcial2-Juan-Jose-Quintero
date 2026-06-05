from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

from recargaya.recharge import calculate_recharge, MIN_AMOUNT, MAX_AMOUNT

app = FastAPI(title="RecargaYa API", version="1.0.0")


class RechargeRequest(BaseModel):
    amount: int
    premium: bool = False

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("El monto debe ser un número positivo")
        return v


class RechargeResponse(BaseModel):
    amount: int
    bonus_percent: int


@app.post("/recharge", response_model=RechargeResponse, status_code=200)
def recharge(request: RechargeRequest) -> RechargeResponse:
    try:
        result = calculate_recharge(amount=request.amount, premium=request.premium)
        return RechargeResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
