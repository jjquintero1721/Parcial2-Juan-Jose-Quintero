# Tabla de Casos de Prueba — RecargaYa S.A.S.

## Técnicas aplicadas
- **Partición de equivalencia**: agrupa entradas en clases que el sistema trata de forma idéntica.
- **Valores límite**: prueba los bordes exactos de cada clase para detectar errores de comparación.

---

## Clases de equivalencia

| Clase | Rango | Tipo | Resultado esperado |
|-------|-------|------|--------------------|
| CE1 | amount < 1.000 | Inválida | `ValueError` |
| CE2 | 1.000 ≤ amount ≤ 9.999 | Válida | bonus = 0% |
| CE3 | 10.000 ≤ amount ≤ 29.999 | Válida | bonus = 10% |
| CE4 | 30.000 ≤ amount ≤ 50.000 | Válida | bonus = 25% |
| CE5 | amount > 50.000 | Inválida | `ValueError` |

---

## Casos de prueba

| # | ID | Monto | Premium | Clase | Técnica | Resultado esperado | ¿Pasa? |
|---|----|-------|---------|-------|---------|-------------------|--------|
| 1 | CP-01 | 999 | No | CE1 | Valor límite (min − 1) | `ValueError` | si |
| 2 | CP-02 | 1.000 | No | CE2 | Valor límite (min) | bonus = 0% | si |
| 3 | CP-03 | 1.001 | No | CE2 | Valor límite (min + 1) | bonus = 0% | si |
| 4 | CP-04 | 5.000 | No | CE2 | Representante de clase | bonus = 0% | si |
| 5 | CP-05 | 9.999 | No | CE2 | Valor límite (umbral 10k − 1) | bonus = 0% | si |
| 6 | CP-06 | 10.000 | No | CE3 | Valor límite (umbral 10k) | bonus = 10% | si |
| 7 | CP-07 | 10.001 | No | CE3 | Valor límite (umbral 10k + 1) | bonus = 10% | si |
| 8 | CP-08 | 20.000 | No | CE3 | Representante de clase | bonus = 10% | si |
| 9 | CP-09 | 29.999 | No | CE3 | Valor límite (umbral 30k − 1) | bonus = 10% | si |
| 10 | CP-10 | 30.000 | No | CE4 | Valor límite (umbral 30k) | bonus = 25% | si |
| 11 | CP-11 | 30.001 | No | CE4 | Valor límite (umbral 30k + 1) | bonus = 25% | si |
| 12 | CP-12 | 49.999 | No | CE4 | Representante de clase | bonus = 25% | si |
| 13 | CP-13 | 50.000 | No | CE4 | Valor límite (max) | bonus = 25% | si |
| 14 | CP-14 | 50.001 | No | CE5 | Valor límite (max + 1) | `ValueError` | si |
| 15 | CP-15 | 5.000 | Sí | CE2 | Premium sin bonus base | bonus = 5% | si |
| 16 | CP-16 | 10.000 | Sí | CE3 | Premium con bonus 10% | bonus = 15% | si |
| 17 | CP-17 | 30.000 | Sí | CE4 | Premium con bonus 25% | bonus = 30% | si |

---

## Resumen de cobertura

| Condición | Casos cubiertos |
|-----------|-----------------|
| Monto mínimo inválido | CP-01 |
| Monto máximo inválido | CP-14 |
| Sin bonificación | CP-02, CP-03, CP-04, CP-05 |
| Bonificación 10% | CP-06, CP-07, CP-08, CP-09 |
| Bonificación 25% | CP-10, CP-11, CP-12, CP-13 |
| Premium adicional | CP-15, CP-16, CP-17 |
