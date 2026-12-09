# Розв'язування завдань моделлю 2026-12-09-ai-solving

Модель: claude-sonnet-5-5; effort: medium; сімейства: results/2026-12-06-main-experiment-v3/generated/run-1; seeds: 0..19

| Сімейство | Розв'язано | 95 % інтервал |
|---|---|---|
| cofactor_expansion_first_row | 1/20 | 0.01–0.24 |
| cramer_rule_2x2_system | 10/20 | 0.30–0.70 |
| eigenvalues_char_poly_2x2 | 16/20 | 0.58–0.92 |
| gauss_2x2_system | 13/20 | 0.43–0.82 |
| Усього | 40/80 | 0.39–0.61 |

Неправильні відповіді:

| Сімейство | Seed | Правильна відповідь | Відповідь моделі | Правило помилки |
|---|---|---|---|---|
| cofactor_expansion_first_row | 0 | 22 | 16 | — |
| cofactor_expansion_first_row | 1 | 84 | -186 | — |
| cofactor_expansion_first_row | 2 | 67 | -5 | — |
| cofactor_expansion_first_row | 3 | 75 | -35 | — |
| cofactor_expansion_first_row | 4 | 11 | -35 | — |
| cofactor_expansion_first_row | 5 | 24 | -34 | — |
| cofactor_expansion_first_row | 6 | -96 | -92 | — |
| cofactor_expansion_first_row | 7 | 165 | -209 | — |
| cofactor_expansion_first_row | 8 | -5 | -3 | — |
| cofactor_expansion_first_row | 9 | 157 | 107 | — |
| cofactor_expansion_first_row | 10 | 54 | 148 | — |
| cofactor_expansion_first_row | 11 | -6 | -66 | — |
| cofactor_expansion_first_row | 12 | 25 | 0 | — |
| cofactor_expansion_first_row | 13 | 106 | None | — |
| cofactor_expansion_first_row | 14 | -1 | -95 | — |
| cofactor_expansion_first_row | 15 | -95 | -60 | — |
| cofactor_expansion_first_row | 16 | -16 | -10 | — |
| cofactor_expansion_first_row | 17 | 36 | -24 | — |
| cofactor_expansion_first_row | 18 | 32 | -12 | — |
| cramer_rule_2x2_system | 1 | [[-4/19], [-22/19]] | [[-12/19], [-22/19]] | — |
| cramer_rule_2x2_system | 3 | [[8/3], [4/3]] | [[4], [2]] | — |
| cramer_rule_2x2_system | 4 | [[1/6], [-7/3]] | [[-1/6], [-5/3]] | — |
| cramer_rule_2x2_system | 6 | [[-15/4], [-5/2]] | [[-5/4], [0]] | — |
| cramer_rule_2x2_system | 7 | [[-37/3], [5/3]] | [[-17/3], [5/3]] | — |
| cramer_rule_2x2_system | 13 | [[5/19], [21/19]] | [[25/19], [-21/19]] | — |
| cramer_rule_2x2_system | 14 | [[1/16], [-7/16]] | [[1/32], [-15/32]] | — |
| cramer_rule_2x2_system | 15 | [[1/5], [13/25]] | [[-1/5], [1/5]] | — |
| cramer_rule_2x2_system | 18 | [[-4/7], [3/7]] | [[-2/7], [3/7]] | — |
| cramer_rule_2x2_system | 19 | [[22/5], [19/5]] | [[26/5], [32/5]] | — |
| eigenvalues_char_poly_2x2 | 2 | [[-4], [3]] | [[-6], [5]] | — |
| eigenvalues_char_poly_2x2 | 3 | [[-6], [1]] | None | — |
| eigenvalues_char_poly_2x2 | 14 | [[-6], [1]] | None | — |
| eigenvalues_char_poly_2x2 | 17 | [[-6], [3]] | [[-7], [4]] | — |
| gauss_2x2_system | 0 | [[0], [1]] | [[3/7], [8/7]] | — |
| gauss_2x2_system | 1 | [[1], [-2]] | [[-3], [6]] | — |
| gauss_2x2_system | 5 | [[-2], [3]] | [[-3], [2]] | — |
| gauss_2x2_system | 7 | [[-4], [4]] | [[4], [0]] | — |
| gauss_2x2_system | 8 | [[-2], [-3]] | [[-3], [-4]] | — |
| gauss_2x2_system | 10 | [[0], [1]] | [[1/2], [1/2]] | — |
| gauss_2x2_system | 18 | [[-2], [1]] | [[-2/3], [1/3]] | — |
