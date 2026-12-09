import random
from typing import Any

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2_swap"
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
            x = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            b = sympy.ImmutableMatrix(A * x)
            params = {"A": A, "b": b}
            if any(abs(v) > 5 for v in b):
                continue
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters) -> contracts.ParameterProblem | None:
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shapes"
            )
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient; pivots must be nonzero"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "coefficient matrix is singular"
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs) -> str:
        def term(c, var, first):
            c = int(c)
            if c == 0:
                return ""
            mag = "" if abs(c) == 1 else str(abs(c))
            if first:
                return ("-" if c < 0 else "") + mag + var
            return (" - " if c < 0 else " + ") + mag + var

        t1 = term(c1, "x", True)
        t2 = term(c2, "y", t1 == "")
        left = t1 + t2
        if left == "":
            left = "0"
        return f"{left} = {int(rhs)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {e1}; {e2}."
        return f"Solve the system by Gaussian elimination: {e1}; {e2}."

    def solve(self, parameters) -> sympy.Basic:
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
