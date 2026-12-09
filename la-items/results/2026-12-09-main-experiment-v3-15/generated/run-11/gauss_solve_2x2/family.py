import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _term(coef, var, first):
    c = int(coef)
    mag = abs(c)
    body = var if mag == 1 else f"{mag}{var}"
    if first:
        return ("-" if c < 0 else "") + body
    return (" - " if c < 0 else " + ") + body


def _equation(a, b, rhs):
    return _term(a, "x", True) + _term(b, "y", False) + f" = {int(rhs)}"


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
                2, 2, [rng.randint(-5, 5) for _ in range(4)])
            b = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero coefficient makes the rendered equation ambiguous")
        if any(abs(v) > 5 for v in list(A) + list(b)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entries out of range")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular")
        sol = A.LUsolve(b)
        if any(not sympy.Integer(1).is_integer or not v.is_integer
               for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "solution is not an integer")
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = _equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = _equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {e1}; {e2}."
        return f"Solve the system by Gaussian elimination: {e1}; {e2}."

    def solve(self, parameters) -> sympy.Basic:
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination(swapped)
        return linear_systems.back_substitution(echelon)

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.LUsolve(b))
