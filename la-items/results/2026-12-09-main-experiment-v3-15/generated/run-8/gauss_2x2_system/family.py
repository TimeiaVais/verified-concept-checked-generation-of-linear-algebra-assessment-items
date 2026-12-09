import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


def _term(coef, var, first):
    c = int(coef)
    mag = abs(c)
    body = var if mag == 1 else str(mag) + var
    if first:
        return ("-" if c < 0 else "") + body
    return (" - " if c < 0 else " + ") + body


def _equation(a, b):
    return _term(a, "x", True) + _term(b, "y", False)


class GaussSolve2x2Swap:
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

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "The coefficient matrix is singular."
            )
        for v in A:
            if v == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "Zero coefficient is not allowed."
                )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = _equation(A[0, 0], A[0, 1]) + " = " + str(int(b[0, 0]))
        e2 = _equation(A[1, 0], A[1, 1]) + " = " + str(int(b[1, 0]))
        if language == "uk":
            head = "Розв'яжіть систему методом Гаусса: "
        else:
            head = "Solve the system by Gaussian elimination: "
        return head + e1 + "; " + e2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
