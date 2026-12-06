# Генерування 2026-12-06-main-experiment

Модель: claude-sonnet-5-5; effort: medium; спроб: до 3; seeds: 0..199; повторів: 5

## Підсумок

| Ціль | Прийнято | Спроб до прийняття (сер.) | Коректність варіантів (сер.) | Валідність дистракторів (сер.) |
|---|---|---|---|---|
| determinant_3x3_cofactor_row_1 | 5/5 | 1.40 | 1.000 | 0.944 |
| eigenvalues_2x2_characteristic_polynomial | 5/5 | 2.00 | 1.000 | 0.140 |
| solve_2x2_linear_system_cramer | 0/5 | 0.00 | 0.000 | — |
| solve_2x2_linear_system_gaussian | 4/5 | 1.25 | 1.000 | — |

Відхилені спроби за етапом і причиною:

- concept_check: concept_mismatch: 8
- independent_recomputation: reference_mismatch: 7
- execution: crashed: 6
- text_program_agreement: text_parameters_mismatch: 2
- parameter_validity: wrong_shape: 2
- parameter_validity: degenerate_parameters: 1

## determinant_3x3_cofactor_row_1, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'list' object has no attribute 'shape' |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-2], [2]]), reference gave (-2, 2) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | text_program_agreement | text_parameters_mismatch | text shows {'A': Matrix([ [ 2,  2], [-5, -1]]), 'b': Matrix([ [3], [2]])}, program has {'coefficients': Matrix([ [ 2,  2], [-5, -1]]), 'constants': Matrix([ [3], [2]])} |
| 2 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 3 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' |

Результат: не прийнято

## solve_2x2_linear_system_gaussian, повтор 1

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | text_program_agreement | text_parameters_mismatch | text shows {'A': Matrix([ [ 1,  1], [-5, -1]]), 'b': Matrix([ [  5], [-17]])}, program has {'coefficients': Matrix([ [ 1,  1], [-5, -1]]), 'constants': Matrix([ [  5], [-17]])} |
| 2 | claude-sonnet-5-5 | parameter_validity | degenerate_parameters | first pivot is zero; a row swap is not a step of this library yet |
| 3 | claude-sonnet-5-5 | parameter_validity | wrong_shape | expected {'A': (2, 2), 'b': (2, 1)}, got {'A': (2, 2), 'b': (2, 1), 'factor': None} |

Результат: не прийнято

## determinant_3x3_cofactor_row_1, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-2], [2]]), reference gave (-2, 2) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 2

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 2 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' |
| 3 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |

Результат: не прийнято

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
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-2], [2]]), reference gave (-2, 2) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 2 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 3 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' |

Результат: не прийнято

## solve_2x2_linear_system_gaussian, повтор 3

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | parameter_validity | wrong_shape | expected {'A': (2, 2), 'b': (2, 1)}, got {'A': (2, 2), 'b': (2, 1), 'factor': None} |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-2], [2]]), reference gave (-2, 2) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 2 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' |
| 3 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |

Результат: не прийнято

## solve_2x2_linear_system_gaussian, повтор 4

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## determinant_3x3_cofactor_row_1, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave 22, reference gave -20 |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## eigenvalues_2x2_characteristic_polynomial, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-2], [2]]), reference gave (-2, 2) |
| 2 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято

## solve_2x2_linear_system_cramer, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | concept_check | concept_mismatch | missing ['singularity'], extra [], called but not needed ['singularity'] |
| 2 | claude-sonnet-5-5 | execution | crashed | AttributeError: 'Integer' object has no attribute 'shape' |
| 3 | claude-sonnet-5-5 | independent_recomputation | reference_mismatch | step library gave Matrix([[-5/4], [17/4]]), reference gave (-5/4, 17/4) |

Результат: не прийнято

## solve_2x2_linear_system_gaussian, повтор 5

| Спроба | Модель | Етап | Причина | Деталі |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | прийнято | — | — |

Результат: прийнято
