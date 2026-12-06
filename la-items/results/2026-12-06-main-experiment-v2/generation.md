# Генерування 2026-12-06-main-experiment-v2

Модель: claude-sonnet-5-5; effort: medium; спроб: до 3; seeds: 0..199; повторів: 5

## Підсумок

| Ціль | Прийнято | Спроб до прийняття (сер.) | Коректність варіантів (сер.) | Валідність дистракторів (сер.) |
|---|---|---|---|---|
| determinant_3x3_cofactor_row_1 | 5/5 | 1.00 | 1.000 | 0.944 |
| eigenvalues_2x2_characteristic_polynomial | 5/5 | 1.20 | 1.000 | 0.140 |
| solve_2x2_linear_system_cramer | 3/5 | 2.33 | 1.000 | 0.973 |
| solve_2x2_linear_system_gaussian | 5/5 | 1.00 | 1.000 | — |

Відхилені спроби за етапом і причиною:

- concept_check: concept_mismatch: 5
- text_program_agreement: text_parameters_mismatch: 3
- execution: crashed: 2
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
| 1 | claude-sonnet-5-5 | text_program_agreement | text_parameters_mismatch | text shows {'A': Matrix([ [ 1,  1], [-5, -1]]), 'b': Matrix([ [  5], [-17]])}, program has {'coefficients': Matrix([ [ 1,  1], [-5, -1]]), 'constants': Matrix([ [  5], [-17]])}; parameters: coefficien |
| 2 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 3 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' (module line 75: return linear_systems.cramer_rule_2x2(checked, parameters["b"])) |

Результат: не прийнято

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
| 1 | claude-sonnet-5-5 | static_check | forbidden_import | import math |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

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
| 1 | claude-sonnet-5-5 | text_program_agreement | text_parameters_mismatch | text shows {'A': Matrix([ [4, 5], [3, 4]]), 'b': Matrix([ [ 0], [-1]])}, program has {'coefficients': Matrix([ [4, 5], [3, 4]]), 'constants': Matrix([ [ 0], [-1]])}; parameters: coefficients = [[4, 5] |
| 2 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-1, 1], [3, 1]], b = [[0], [0]] |
| 3 | claude-sonnet-5-5 | прийнято | — | — |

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
| 1 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' (module line 74: return linear_systems.cramer_rule_2x2() |
| 2 | claude-sonnet-5-5 | text_program_agreement | text_parameters_mismatch | text shows {'A': Matrix([ [4, 5], [3, 4]]), 'b': Matrix([ [ 0], [-1]])}, program has {'coefficients': Matrix([ [4, 5], [3, 4]]), 'constants': Matrix([ [ 0], [-1]])}; parameters: coefficients = [[4, 5] |
| 3 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-5, 1], [-5, -5]], b = [[0], [0]] |

Результат: не прийнято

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
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity']; parameters: A = [[-5, 3], [5, 4]], b = [[0], [0]] |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_gaussian, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято
