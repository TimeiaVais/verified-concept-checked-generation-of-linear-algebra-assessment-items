import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSwapSystem2x2:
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
            a = sympy.ImmutableMatrix(
                2, 2, [rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": a, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        a = parameters["A"]
        b = parameters["b"]
        if a.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "The coefficient matrix is singular."
            )
        if any(a[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Zero coefficient makes the equation form degenerate."
            )
        sol = a.inv() * b
        if any(not v.is_integer for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Solution is not integer."
            )
        return None

    @staticmethod
    def _coef(c, var, first):
        mag = abs(c)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return f"-{body}" if c < 0 else body
        return f"- {body}" if c < 0 else f"+ {body}"

    def _equation(self, row, const):
        left = self._coef(row[0], "x", True)
        right = self._coef(row[1], "y", False)
        return f"{left} {right} = {const}"

    def render_question(self, parameters, language):
        a = parameters["A"]
        b = parameters["b"]
        e1 = self._equation([a[0, 0], a[0, 1]], b[0, 0])
        e2 = self._equation([a[1, 0], a[1, 1]], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {e1}; {e2}."
        return f"Solve the system by Gaussian elimination: {e1}; {e2}."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        a = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(a.inv() * b)
