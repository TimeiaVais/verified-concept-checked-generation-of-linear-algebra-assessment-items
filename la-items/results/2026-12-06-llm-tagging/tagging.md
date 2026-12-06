# Розмітка понять 2026-12-06-llm-tagging

Модель: claude-sonnet-5-5; effort: medium; вправ: 29

| Метод | Точний збіг з міткою | Основне поняття | Середній індекс Жаккара |
|---|---|---|---|
| Трасування за графом | 27/29 | 29/29 | 0.990 |
| Розмітка LLM | 13/29 | 29/29 | 0.885 |

| Вправа | Мітка | LLM | Трасування |
|---|---|---|---|
| storozhenko-1.86a | det_2x2 | збіг | збіг |
| storozhenko-1.86b | det_2x2 | збіг | збіг |
| storozhenko-1.88a | det_3x3_triangle | збіг | збіг |
| storozhenko-1.88b | det_3x3_triangle | збіг | збіг |
| storozhenko-1.88v | det_3x3_triangle | збіг | збіг |
| storozhenko-1.91a | cofactor_expansion, cofactor_sign, det_2x2, minor | збіг | збіг |
| storozhenko-1.91b | cofactor_expansion, cofactor_sign, det_2x2, minor | збіг | збіг |
| storozhenko-2.7 | cramer_rule, det_2x2, singularity | зайве slae_matrix_form | збіг |
| storozhenko-2.8 | cramer_rule, det_2x2, singularity | зайве slae_matrix_form | збіг |
| storozhenko-2.9 | cramer_rule, det_2x2, singularity | зайве slae_matrix_form | збіг |
| storozhenko-2.10 | cramer_rule, det_2x2, singularity | зайве slae_matrix_form | збіг |
| storozhenko-2.11 | cofactor_expansion, cofactor_sign, cramer_rule, det_2x2, minor, singularity | бракує singularity; зайве slae_matrix_form | збіг |
| storozhenko-2.12 | cofactor_expansion, cofactor_sign, cramer_rule, det_2x2, minor, singularity | збіг | збіг |
| storozhenko-2.13 | cofactor_expansion, cofactor_sign, cramer_rule, det_2x2, minor, singularity | бракує singularity; зайве slae_matrix_form | збіг |
| storozhenko-2.14 | cofactor_expansion, cofactor_sign, cramer_rule, det_2x2, minor, singularity | зайве slae_matrix_form | збіг |
| storozhenko-2.15 | back_substitution, elementary_row_ops, gauss_forward, slae_matrix_form | збіг | збіг |
| storozhenko-2.17 | back_substitution, elementary_row_ops, gauss_forward, slae_matrix_form | збіг | збіг |
| storozhenko-2.18 | back_substitution, elementary_row_ops, gauss_forward, slae_matrix_form | збіг | збіг |
| storozhenko-2.19 | back_substitution, elementary_row_ops, gauss_forward, slae_matrix_form | збіг | збіг |
| storozhenko-2.20 | back_substitution, elementary_row_ops, gauss_forward, slae_matrix_form | збіг | збіг |
| storozhenko-2.39 | characteristic_polynomial, det_2x2, eigenvalue, matrix_linear_ops | бракує matrix_linear_ops | збіг |
| storozhenko-2.41 | characteristic_polynomial, det_2x2, eigenvalue, matrix_linear_ops | бракує matrix_linear_ops | збіг |
| storozhenko-2.42 | characteristic_polynomial, det_2x2, eigenvalue, matrix_linear_ops | бракує matrix_linear_ops | збіг |
| storozhenko-2.43 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | збіг |
| storozhenko-2.44 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | збіг |
| storozhenko-2.45 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | бракує cofactor_sign |
| storozhenko-2.46 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | збіг |
| storozhenko-2.47 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | бракує cofactor_sign |
| storozhenko-2.48 | characteristic_polynomial, cofactor_expansion, cofactor_sign, det_2x2, eigenvalue, matrix_linear_ops, minor | бракує matrix_linear_ops | збіг |
