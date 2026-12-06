import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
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
            entries = [rng.randint(-5, 5) for _ in range(4)]
            sol = [rng.randint(-5, 5) for _ in range(2)]
            a = sympy.ImmutableMatrix(2, 2, entries)
            b = sympy.ImmutableMatrix(
                2,
                1,
                [
                    entries[0] * sol[0] + entries[1] * sol[1],
                    entries[2] * sol[0] + entries[3] * sol[1],
                ],
            )
            params = {"A": a, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        a = parameters["A"]
        for i in range(2):
            for j in range(2):
                if a[i, j] == 0:
                    return contracts.ParameterProblem(
                        "degenerate_parameters",
                        "all coefficients must be nonzero",
                    )
        if a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "coefficient matrix is singular"
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        c1 = int(c1)
        c2 = int(c2)
        if c1 == 1:
            first = "x"
        elif c1 == -1:
            first = "-x"
        else:
            first = f"{c1}x"
        sign = "+" if c2 > 0 else "-"
        mag = abs(c2)
        second = "y" if mag == 1 else f"{mag}y"
        return f"{first} {sign} {second} = {int(rhs)}"

    def render_question(self, parameters, language) -> str:
        a = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(a[0, 0], a[0, 1], b[0, 0])
        e2 = self._equation(a[1, 0], a[1, 1], b[1, 0])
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
        x, y = sympy.symbols("x y")
        res = sympy.solve(list(a * sympy.Matrix([x, y]) - b), [x, y], dict=True)[0]
        return sympy.ImmutableMatrix([res[x], res[y]])
