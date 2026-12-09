import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _equation(a, b, c):
    out = ""
    for idx, (coef, var) in enumerate(((a, "x"), (b, "y"))):
        coef = int(coef)
        mag = abs(coef)
        body = ("" if mag == 1 else str(mag)) + var
        if idx == 0:
            out += ("-" if coef < 0 else "") + body
        else:
            out += (" - " if coef < 0 else " + ") + body
    return out + " = " + str(int(c))


class GaussSystem2x2:
    name = "gauss_system_2x2_swap"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)])
            sol = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)])
            b = sympy.ImmutableMatrix(A * sol)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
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

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join([
            _equation(A[0, 0], A[0, 1], b[0, 0]),
            _equation(A[1, 0], A[1, 1], b[1, 0]),
        ])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + eqs + "."
        return "Solve the system by Gaussian elimination: " + eqs + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
