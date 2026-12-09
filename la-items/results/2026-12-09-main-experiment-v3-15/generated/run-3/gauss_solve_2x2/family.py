import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            sol = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)]
            )
            b = sympy.ImmutableMatrix(A * sol)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero coefficient: equation would lack an unknown or "
                "the row operations would be trivial",
            )
        if A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "the coefficient matrix is singular",
            )
        return None

    def _lhs(self, a, c):
        def coef(k, name, first):
            k = int(k)
            mag = "" if abs(k) == 1 else str(abs(k))
            if first:
                return ("-" if k < 0 else "") + mag + name
            return (" - " if k < 0 else " + ") + mag + name
        return coef(a, "x", True) + coef(c, "y", False)

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._lhs(A[0, 0], A[0, 1]) + " = " + str(int(b[0, 0]))
        e2 = self._lhs(A[1, 0], A[1, 1]) + " = " + str(int(b[1, 0]))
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
