# Tabla de Casos de Prueba — Módulo de Recargas RecargaYa S.A.S.

## Reglas de negocio
- Rango válido: $1.000 – $50.000 (inclusive)
- Monto < $1.000 o > $50.000 → RECHAZADA, 0% bonificación
- $1.000 ≤ monto < $10.000 → 0% bonificación base
- $10.000 ≤ monto < $30.000 → 10% bonificación base
- $30.000 ≤ monto ≤ $50.000 → 25% bonificación base
- Plan PREMIUM → +5 puntos porcentuales adicionales sobre la bonificación base

---

## Particiones de equivalencia

| Clase | Rango | Descripción |
|-------|-------|-------------|
| CE1 | monto < 1.000 | Inválido — por debajo del mínimo |
| CE2 | 1.000 ≤ monto < 10.000 | Válido sin bonificación |
| CE3 | 10.000 ≤ monto < 30.000 | Válido con 10% bonificación |
| CE4 | 30.000 ≤ monto ≤ 50.000 | Válido con 25% bonificación |
| CE5 | monto > 50.000 | Inválido — por encima del máximo |

---

## Tabla de casos de prueba

| ID   | Descripción                                      | Monto   | Plan    | Bonificación Esperada | Resultado  |
|------|--------------------------------------------------|---------|---------|-----------------------|------------|
| TC01 | Monto por debajo del mínimo (límite inferior-1) | 999     | NORMAL  | 0%                    | RECHAZADA  |
| TC02 | Monto mínimo válido (límite inferior exacto)    | 1000    | NORMAL  | 0%                    | ACEPTADA   |
| TC03 | Monto mínimo válido con plan premium            | 1000    | PREMIUM | 5%                    | ACEPTADA   |
| TC04 | Representante CE2 (sin bonificación)            | 5000    | NORMAL  | 0%                    | ACEPTADA   |
| TC05 | Representante CE2 con plan premium              | 5000    | PREMIUM | 5%                    | ACEPTADA   |
| TC06 | Justo antes del umbral de 10% (límite sup CE2)  | 9999    | NORMAL  | 0%                    | ACEPTADA   |
| TC07 | Justo antes del umbral de 10% con premium       | 9999    | PREMIUM | 5%                    | ACEPTADA   |
| TC08 | Umbral exacto de 10% (límite inf CE3)           | 10000   | NORMAL  | 10%                   | ACEPTADA   |
| TC09 | Umbral exacto de 10% con plan premium           | 10000   | PREMIUM | 15%                   | ACEPTADA   |
| TC10 | Representante CE3 (bonificación 10%)            | 20000   | NORMAL  | 10%                   | ACEPTADA   |
| TC11 | Representante CE3 con plan premium              | 20000   | PREMIUM | 15%                   | ACEPTADA   |
| TC12 | Justo antes del umbral de 25% (límite sup CE3)  | 29999   | NORMAL  | 10%                   | ACEPTADA   |
| TC13 | Justo antes del umbral de 25% con premium       | 29999   | PREMIUM | 15%                   | ACEPTADA   |
| TC14 | Umbral exacto de 25% (límite inf CE4)           | 30000   | NORMAL  | 25%                   | ACEPTADA   |
| TC15 | Umbral exacto de 25% con plan premium           | 30000   | PREMIUM | 30%                   | ACEPTADA   |
| TC16 | Representante CE4 (bonificación 25%)            | 40000   | NORMAL  | 25%                   | ACEPTADA   |
| TC17 | Representante CE4 con plan premium              | 40000   | PREMIUM | 30%                   | ACEPTADA   |
| TC18 | Monto máximo válido (límite superior exacto)    | 50000   | NORMAL  | 25%                   | ACEPTADA   |
| TC19 | Monto máximo válido con plan premium            | 50000   | PREMIUM | 30%                   | ACEPTADA   |
| TC20 | Monto por encima del máximo (límite superior+1) | 50001   | NORMAL  | 0%                    | RECHAZADA  |
| TC21 | Monto por encima del máximo con premium         | 50001   | PREMIUM | 0%                    | RECHAZADA  |
| TC22 | Monto muy por debajo (cero)                     | 0       | NORMAL  | 0%                    | RECHAZADA  |
| TC23 | Monto negativo                                  | -500    | NORMAL  | 0%                    | RECHAZADA  |
| TC24 | Monto muy por encima del máximo                 | 100000  | PREMIUM | 0%                    | RECHAZADA  |

---

## Resumen de valores límite

| Valor  | Clase      | NORMAL bono | PREMIUM bono |
|--------|------------|-------------|--------------|
| 999    | CE1 (inv.) | 0%          | 0%           |
| 1000   | CE2        | 0%          | 5%           |
| 9999   | CE2        | 0%          | 5%           |
| 10000  | CE3        | 10%         | 15%          |
| 29999  | CE3        | 10%         | 15%          |
| 30000  | CE4        | 25%         | 30%          |
| 50000  | CE4        | 25%         | 30%          |
| 50001  | CE5 (inv.) | 0%          | 0%           |
