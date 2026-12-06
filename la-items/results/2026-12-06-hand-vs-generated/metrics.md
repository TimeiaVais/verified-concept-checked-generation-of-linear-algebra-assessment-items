# Метрики запуску 2026-12-06-hand-vs-generated

## Сімейства, написані вручну

| Сімейство | Варіантів | Коректність варіантів | Узгодженість тексту й програми | Concept check | Валідність дистракторів |
|---|---|---|---|---|---|
| determinant_3x3_cofactor_row_1 | 200 | 1.000 | 1.000 | 1.000 | 0.740 (148/200) |
| solve_2x2_linear_system_gaussian | 200 | 1.000 | 1.000 | 1.000 | — |
| solve_2x2_linear_system_cramer | 200 | 1.000 | 1.000 | 1.000 | 0.960 (192/200) |
| eigenvalues_2x2_characteristic_polynomial | 200 | 1.000 | 1.000 | 1.000 | 0.325 (65/200) |

Причини відхилення та проблеми дистракторів:

- determinant_3x3_cofactor_row_1: немає; {'rule det2_plus gives the correct answer': 7, 'rule no_sign gives the correct answer': 44, 'rules no_sign and det2_plus give the same answer': 1}
- solve_2x2_linear_system_gaussian: немає; немає
- solve_2x2_linear_system_cramer: немає; {'rule det2_plus gives no answer': 3, 'rule det2_plus gives the correct answer': 5}
- eigenvalues_2x2_characteristic_polynomial: немає; {'rule det2_plus gives no answer': 130, 'rule lambda_added gives the correct answer': 5}

## Еталонний набір

- Вправ: 29
- Відповідь збігається з книжкою: 27; опечатки: storozhenko-1.91b, storozhenko-2.19
- Точний збіг вектора з міткою: 27/29
- Основне поняття знайдено: 29/29
- Середній індекс Жаккара: 0.990
- Розбіжності: {'storozhenko-2.45': {'missing': ['cofactor_sign'], 'extra': []}, 'storozhenko-2.47': {'missing': ['cofactor_sign'], 'extra': []}}

## Згенеровані сімейства

- Збережено: 5; спроб до прийняття: {'cofactor_expansion_first_row_3x3': 1, 'cofactor_expansion_first_row_det3': 1, 'cramer_2x2_singularity': 3, 'eigenvalues_via_characteristic_polynomial_2x2': 2, 'gauss_2x2_swap_system': 1}

| Сімейство | Варіантів | Коректність варіантів | Узгодженість тексту й програми | Concept check | Валідність дистракторів |
|---|---|---|---|---|---|
| cofactor_expansion_first_row_3x3 | 200 | 1.000 | 1.000 | 1.000 | 0.920 (184/200) |
| cofactor_expansion_first_row_det3 | 200 | 1.000 | 1.000 | 1.000 | 0.980 (196/200) |
| cramer_2x2_singularity | 200 | 0.985 | 1.000 | 0.985 | 0.959 (189/197) |
| eigenvalues_via_characteristic_polynomial_2x2 | 200 | 1.000 | 1.000 | 1.000 | 0.140 (28/200) |
| gauss_2x2_swap_system | 200 | 1.000 | 1.000 | 1.000 | — |

Причини відхилення та проблеми дистракторів:

- cofactor_expansion_first_row_3x3: немає; {'rule det2_plus gives the correct answer': 4, 'rule no_sign gives the correct answer': 9, 'rules no_sign and det2_plus give the same answer': 3}
- cofactor_expansion_first_row_det3: немає; {'rule det2_plus gives the correct answer': 2, 'rules no_sign and det2_plus give the same answer': 2}
- cramer_2x2_singularity: {'concept_check: concept_mismatch': 3}; {'rule det2_plus gives no answer': 3, 'rule det2_plus gives the correct answer': 5}
- eigenvalues_via_characteristic_polynomial_2x2: немає; {'rule det2_plus gives no answer': 51, 'rule det2_plus gives the correct answer': 120, 'rule lambda_added gives the correct answer': 1}
- gauss_2x2_swap_system: немає; немає
