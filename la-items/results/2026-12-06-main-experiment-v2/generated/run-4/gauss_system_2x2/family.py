import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


class GaussSystem2x2:
    name = "gauss_system_2x2"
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
            a = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            sol = sympy.ImmutableMatrix([rng.randint(-5, 5), rng.randint(-5, 5)])
            b = sympy.ImmutableMatrix(a * sol)
            params = {"A": a, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        a = parameters["A"]
        if any(v == 0 for v in a):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "all coefficients must be nonzero for the elimination steps",
            )
        if a.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular"
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        text = ""
        for i, (c, var) in enumerate(((c1, "x"), (c2, "y"))):
            c = int(c)
            mag = abs(c)
            body = var if mag == 1 else str(mag) + var
            if i == 0:
                text += ("-" if c < 0 else "") + body
            else:
                text += (" - " if c < 0 else " + ") + body
        return text + " = " + str(int(rhs))

    def render_question(self, parameters, language):
        a = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation(a[0, 0], a[0, 1], b[0, 0])
        eq2 = self._equation(a[1, 0], a[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + eq1 + "; " + eq2 + "."
        return "Solve the system by Gaussian elimination: " + eq1 + "; " + eq2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        a = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(a.LUsolve(b))
