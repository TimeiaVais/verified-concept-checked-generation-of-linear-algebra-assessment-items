import random
import typing
from collections.abc import Mapping

import sympy

from la_items import contracts
from la_items.steplib import determinants
from la_items.steplib import eigenvalues


class EigenvaluesViaCharPoly2x2:
    name = "eigenvalues_via_characteristic_polynomial_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset(
            {
                "characteristic_polynomial",
                "det_2x2",
                "eigenvalue",
                "matrix_linear_ops",
            }
        )
    )
    parameter_shapes: dict[str, tuple[int, int]] = {"A": (2, 2)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [sympy.Integer(rng.randint(-5, 5)) for _ in range(4)]
            params = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(
        self, parameters: Mapping[str, sympy.Basic]
    ) -> "contracts.ParameterProblem | None":
        A = parameters["A"]
        if tuple(A.shape) != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 2x2."
            )
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        for v in (a, b, c, d):
            if not v.is_integer or abs(v) > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "Entries must be integers in [-5, 5]."
                )
        disc = (a - d) ** 2 + 4 * b * c
        if disc < 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Eigenvalues are not real."
            )
        if disc == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "Repeated eigenvalue; want two distinct ones."
            )
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Eigenvalues are not integers."
            )
        return None

    @staticmethod
    def _matrix_text(A: sympy.Basic) -> str:
        rows = []
        for i in range(A.shape[0]):
            rows.append("[" + ", ".join(str(A[i, j]) for j in range(A.shape[1])) + "]")
        return "[" + ", ".join(rows) + "]"

    def render_question(
        self, parameters: Mapping[str, sympy.Basic], language: str
    ) -> str:
        text = self._matrix_text(parameters["A"])
        if language == "uk":
            return (
                "Знайдіть власні значення матриці A за допомогою "
                f"характеристичного многочлена, A = {text}. "
                "Запишіть їх у порядку зростання."
            )
        return (
            "Find the eigenvalues of A using the characteristic polynomial, "
            f"A = {text}. List them in increasing order."
        )

    def solve(self, parameters: Mapping[str, sympy.Basic]) -> sympy.Basic:
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(
        self, parameters: Mapping[str, sympy.Basic]
    ) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        values = []
        for val, mult in A.eigenvals().items():
            values.extend([val] * mult)
        values = sorted(values, key=lambda v: float(v))
        return sympy.ImmutableMatrix(len(values), 1, values)
