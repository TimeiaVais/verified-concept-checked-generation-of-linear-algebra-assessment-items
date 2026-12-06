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


def _equation(a, b, c):
    return _term(a, "x", True) + _term(b, "y", False) + " = " + str(int(c))


class GaussSolve2x2:
    name = "gauss_solve_2x2"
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
            entries = [rng.randint(-5, 5) for _ in range(4)]
            sol = [rng.randint(-5, 5) for _ in range(2)]
            consts = [
                entries[0] * sol[0] + entries[1] * sol[1],
                entries[2] * sol[0] + entries[3] * sol[1],
            ]
            parameters = {
                "A": sympy.ImmutableMatrix(2, 2, [sympy.Integer(e) for e in entries]),
                "b": sympy.ImmutableMatrix(2, 1, [sympy.Integer(c) for c in consts]),
            }
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shapes"
            )
        if any(e == 0 for e in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in A"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix"
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eqs = (
            _equation(A[0, 0], A[0, 1], b[0, 0])
            + "; "
            + _equation(A[1, 0], A[1, 1], b[1, 0])
        )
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
        return sympy.ImmutableMatrix(A.LUsolve(b))
