# Генерування 2026-12-09-main-experiment-v3-15

Модель: claude-sonnet-5-5; effort: medium; спроб: до 3; seeds: 0..199; повторів: 15

## Підсумок

| Ціль | Прийнято | 95 % інтервал | Спроб до прийняття (сер.) | Коректність варіантів (сер.) | Валідність дистракторів (сер.) |
|---|---|---|---|---|---|
| determinant_3x3_cofactor_row_1 | 15/15 | 0.80–1.00 | 1.00 | 1.000 | 0.964 |
| eigenvalues_2x2_characteristic_polynomial | 15/15 | 0.80–1.00 | 1.07 | 1.000 | 0.165 |
| solve_2x2_linear_system_cramer | 15/15 | 0.80–1.00 | 1.80 | 1.000 | 0.949 |
| solve_2x2_linear_system_gaussian | 15/15 | 0.80–1.00 | 1.00 | 1.000 | — |
| Усього | 60/60 | 0.94–1.00 | | | |

Відхилені спроби за етапом і причиною:

- concept_check: concept_mismatch: 12
- static_check: forbidden_import: 1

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
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 2], [4, 2]], b = [[0], [0]] |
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
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-3, 5], [4, 2]], b = [[0], [0]] |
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
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 6

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 6

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 6

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 2], [4, 2]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 6

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 7

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 7

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 7

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 2], [4, 2]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 7

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 8

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 8

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | static_check | forbidden_import | import math |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 8

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 8

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 9

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 9

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 9

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 9

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 10

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 10

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 10

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-5, 3], [5, 4]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 10

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 11

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 11

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 11

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 11

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 12

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 12

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 12

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 12

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 13

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 13

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 13

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 2], [4, 2]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 13

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 14

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 14

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 14

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 14

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 15

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 15

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 15

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 15

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято
