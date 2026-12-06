import random
from typing import Any

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


class GaussSystem2x2Family:
    name = "gauss_2x2_system"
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
            a = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            sol = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)]
            )
            b = sympy.ImmutableMatrix(a * sol)
            params = {"A": a, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(
        self, parameters: Any
    ) -> contracts.ParameterProblem | None:
        a = parameters["A"]
        b = parameters["b"]
        if a.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shape"
            )
        if a.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "coefficient matrix is singular"
            )
        if any(v == 0 for v in a):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero coefficient; the pivot after the row swap must be nonzero "
                "and the sentence form needs all coefficients",
            )
        if any(abs(v) > 5 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters", "constants out of range"
            )
        return None

    def render_question(self, parameters: Any, language: str) -> str:
        a = parameters["A"]
        b = parameters["b"]

        def first(c: int, var: str) -> str:
            if c == 1:
                return var
            if c == -1:
                return "-" + var
            return f"{c}{var}"

        def second(c: int, var: str) -> str:
            sign = " + " if c > 0 else " - "
            m = abs(c)
            return sign + (var if m == 1 else f"{m}{var}")

        def eq(i: int) -> str:
            return (
                first(int(a[i, 0]), "x")
                + second(int(a[i, 1]), "y")
                + f" = {int(b[i, 0])}"
            )

        body = f"{eq(0)}; {eq(1)}."
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {body}"
        return f"Solve the system by Gaussian elimination: {body}"

    def solve(self, parameters: Any) -> sympy.Basic:
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters: Any) -> sympy.Basic:
        a = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(a.inv() * b)
