import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2_swap"
    target_concepts = contracts.ConceptVector(
        frozenset(
            {
                "back_substitution",
                "elementary_row_ops",
                "gauss_forward",
                "slae_matrix_form",
            }
        )
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A[0, 0] == 0 or A[1, 0] == 0 or A[0, 1] == 0 or A[1, 1] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Every coefficient must be nonzero so that all unknowns appear "
                "and elimination is needed.",
            )
        if A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "The coefficient matrix is singular.",
            )
        return None

    def _equation(self, a, c, rhs):
        def coef(k):
            if k == 1:
                return "x"
            if k == -1:
                return "-x"
            return str(k) + "x"

        first = coef(int(a[0]))
        sign = " + " if a[1] > 0 else " - "
        k = abs(int(a[1]))
        second = "y" if k == 1 else str(k) + "y"
        return first + sign + second + " = " + str(int(rhs))

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation([A[0, 0], A[0, 1]], None, b[0, 0])
        e2 = self._equation([A[1, 0], A[1, 1]], None, b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + e1 + "; " + e2 + "."
        return "Solve the system by Gaussian elimination: " + e1 + "; " + e2 + "."

    def solve(self, parameters) -> sympy.Basic:
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
