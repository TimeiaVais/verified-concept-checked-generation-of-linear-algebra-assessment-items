# Генерування 2026-12-06-main-experiment-v3

Модель: claude-sonnet-5-5; effort: medium; спроб: до 3; seeds: 0..199; повторів: 5

## Підсумок

| Ціль | Прийнято | Спроб до прийняття (сер.) | Коректність варіантів (сер.) | Валідність дистракторів (сер.) |
|---|---|---|---|---|
| determinant_3x3_cofactor_row_1 | 5/5 | 1.00 | 1.000 | 0.968 |
| eigenvalues_2x2_characteristic_polynomial | 5/5 | 1.20 | 1.000 | 0.140 |
| solve_2x2_linear_system_cramer | 5/5 | 1.80 | 1.000 | 0.970 |
| solve_2x2_linear_system_gaussian | 5/5 | 1.00 | 1.000 | — |

Відхилені спроби за етапом і причиною:

- concept_check: concept_mismatch: 3
- static_check: forbidden_import: 1
- execution: crashed: 1

## determinant_3x3_cofactor_row_1, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | execution | crashed | TypeError: Cannot set values of <class 'sympy.matrices.immutable.ImmutableDenseMatrix'> (module line 84: x[:, 0] = b) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | static_check | forbidden_import | import math |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-3, 5], [4, 2]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято
