from behave import given, when, then
from recargaya.recharge import calculate_recharge


@given("un monto de recarga de {amount:d} pesos")
def step_set_amount(context, amount):
    context.amount = amount
    context.premium = False


@given("el usuario es premium")
def step_set_premium(context):
    context.premium = True


@given("el usuario no es premium")
def step_set_not_premium(context):
    context.premium = False


@when("se procesa la recarga")
def step_process_recharge(context):
    try:
        context.result = calculate_recharge(
            amount=context.amount, premium=context.premium
        )
        context.error = None
    except ValueError as e:
        context.result = None
        context.error = e


@then("se debe rechazar con un error de monto inválido")
def step_check_error(context):
    assert context.error is not None, "Se esperaba un ValueError pero no se lanzó"
    assert "monto" in str(context.error).lower()


@then("el porcentaje de bonificación debe ser {bonus:d}")
def step_check_bonus(context, bonus):
    assert context.result is not None, f"La recarga falló con error: {context.error}"
    assert context.result["bonus_percent"] == bonus, (
        f"Se esperaba {bonus}% pero se obtuvo {context.result['bonus_percent']}%"
    )
