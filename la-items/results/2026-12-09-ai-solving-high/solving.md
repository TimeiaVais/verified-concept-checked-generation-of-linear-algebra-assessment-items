# Розв'язування завдань моделлю 2026-12-09-ai-solving-high

Модель: claude-sonnet-5-5; effort: high; сімейства: results/2026-12-06-main-experiment-v3/generated/run-1; seeds: 0..19

| Сімейство | Розв'язано | 95 % інтервал |
|---|---|---|
| cofactor_expansion_first_row | 19/20 | 0.76–0.99 |
| cramer_rule_2x2_system | 14/20 | 0.48–0.85 |
| eigenvalues_char_poly_2x2 | 18/20 | 0.70–0.97 |
| gauss_2x2_system | 15/20 | 0.53–0.89 |
| Усього | 66/80 | 0.73–0.89 |

Неправильні відповіді:

| Сімейство | Seed | Правильна відповідь | Відповідь моделі | Правило помилки |
|---|---|---|---|---|
| cofactor_expansion_first_row | 10 | 54 | None | — |
| cramer_rule_2x2_system | 4 | [[1/6], [-7/3]] | [[-1/6], [-5/3]] | — |
| cramer_rule_2x2_system | 6 | [[-15/4], [-5/2]] | [[-5/4], [0]] | — |
| cramer_rule_2x2_system | 7 | [[-37/3], [5/3]] | [[-17/3], [5/3]] | — |
| cramer_rule_2x2_system | 13 | [[5/19], [21/19]] | [[25/19], [-9/19]] | — |
| cramer_rule_2x2_system | 18 | [[-4/7], [3/7]] | [[-2/7], [3/7]] | — |
| cramer_rule_2x2_system | 19 | [[22/5], [19/5]] | [[26/5], [4]] | — |
| eigenvalues_char_poly_2x2 | 2 | [[-4], [3]] | [[-6], [5]] | — |
| eigenvalues_char_poly_2x2 | 17 | [[-6], [3]] | [[-7], [4]] | — |
| gauss_2x2_system | 0 | [[0], [1]] | [[3/7], [8/7]] | — |
| gauss_2x2_system | 5 | [[-2], [3]] | [[-3], [2]] | — |
| gauss_2x2_system | 7 | [[-4], [4]] | [[4], [0]] | — |
| gauss_2x2_system | 10 | [[0], [1]] | [[1/2], [1/2]] | — |
| gauss_2x2_system | 14 | [[-1], [-1]] | [[-1], [-1/2]] | — |
