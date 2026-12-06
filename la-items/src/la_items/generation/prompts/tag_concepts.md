You label exercises of a linear algebra course with the concepts a student must apply to solve
them. The labels are concept ids from the course concept graph below.

## Concept graph

$concepts

## Labelling rules

- List the concepts whose steps the solution actually performs, including sub-steps such as the
  2×2 determinants inside a larger method. Do not list a prerequisite that is only known, not
  applied.
- Label only the part of the exercise named in the task.
- Where the exercise names no method, use the method the textbook uses for that topic:
  - a 3×3 determinant is computed by the six-term (triangle) formula: `det_3x3_triangle`;
  - Cramer's rule for 3×3 systems expands the 3×3 determinants by a line: `cofactor_expansion`,
    `minor`, `cofactor_sign`, `det_2x2`;
  - for eigenvalues, det(A − λE) is expanded by the first row.

## Exercise

$exercise

Return the concept ids as JSON.
