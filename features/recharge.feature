Feature: Recarga de celular
  Como usuario de RecargaYa S.A.S.
  Quiero recargar mi celular con un monto válido
  Para recibir datos de bonificación según las reglas del negocio

  Scenario: Recarga con monto menor al mínimo permitido
    Given un monto de recarga de 500 pesos
    When se procesa la recarga
    Then se debe rechazar con un error de monto inválido

  Scenario: Recarga con monto mayor al máximo permitido
    Given un monto de recarga de 60000 pesos
    When se procesa la recarga
    Then se debe rechazar con un error de monto inválido

  Scenario: Recarga válida sin bonificación
    Given un monto de recarga de 5000 pesos
    And el usuario no es premium
    When se procesa la recarga
    Then el porcentaje de bonificación debe ser 0

  Scenario: Usuario premium recibe bonificación adicional sobre el 25%
    Given un monto de recarga de 30000 pesos
    And el usuario es premium
    When se procesa la recarga
    Then el porcentaje de bonificación debe ser 30

  Scenario Outline: Bonificación según tramos de monto
    Given un monto de recarga de <monto> pesos
    And el usuario no es premium
    When se procesa la recarga
    Then el porcentaje de bonificación debe ser <bonus>

    Examples:
      | monto  | bonus |
      | 1000   | 0     |
      | 9999   | 0     |
      | 10000  | 10    |
      | 29999  | 10    |
      | 30000  | 25    |
      | 50000  | 25    |
