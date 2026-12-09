import random
from typing import Optional

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _term(coef, var, first):
    c = int(coef)
    sign_neg = c < 0
    mag = abs(c)
    body = var if mag == 1 else f"{mag}{var}"
    if first:
        return ("-" if sign_neg else "") + body
    return (" - " if sign_neg else " + ") + body


def _equation(row, const):
    left = _term(row[0], "x", True) + _term(row[1], "y", False)
    return f"{left} = {int(const)}"


class GaussSolve2x2:
    name = "gauss_solve_2x2_swap"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)])
            sol = sympy.Matrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            b = sympy.ImmutableMatrix(A * sol)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters) -> Optional[contracts.ParameterProblem]:
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong shapes")
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in A")
        if any(abs(v) > 5 for v in A) or any(abs(v) > 5 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entry out of range")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix")
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = _equation([A[0, 0], A[0, 1]], b[0, 0])
        e2 = _equation([A[1, 0], A[1, 1]], b[1, 0])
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
