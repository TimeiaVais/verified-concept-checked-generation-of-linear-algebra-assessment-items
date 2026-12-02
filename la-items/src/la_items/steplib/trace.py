"""Shared trace recorder for instrumented solution steps.

Every library step is declared with @step(concept_id). Calling it appends the
concept to the active trace. A step called outside `recording()` raises, so a
solution cannot run its steps without them being recorded.
"""

import collections.abc
import contextlib
import contextvars
import functools
import typing

from la_items.graph import loader

__all__ = ["CONCEPTS", "perturbing_call", "recording", "replacing_step", "step"]

P = typing.ParamSpec("P")
R = typing.TypeVar("R")

CONCEPTS: typing.Final = loader.load_graph()
_active: contextvars.ContextVar[list[str] | None] = contextvars.ContextVar(
    "active_trace", default=None
)
# The trace position of one step call and the change applied to its output; see perturbing_call.
_perturbation: contextvars.ContextVar[
    tuple[int, collections.abc.Callable[[typing.Any], typing.Any]] | None
] = contextvars.ContextVar("perturbation", default=None)
# A concept and the faulty implementation that replaces its steps; see replacing_step.
_replacement: contextvars.ContextVar[
    tuple[str, collections.abc.Callable[..., typing.Any]] | None
] = contextvars.ContextVar("replacement", default=None)


@contextlib.contextmanager
def recording() -> collections.abc.Iterator[list[str]]:
    """Collect the concepts of all steps called inside the block, in call order.

    Yields
    ------
    list[str]
        The trace. It fills while the block runs.
    """
    trace: list[str] = []
    token = _active.set(trace)

    try:
        yield trace

    finally:
        _active.reset(token)


@contextlib.contextmanager
def perturbing_call(
    call_index: int, change: collections.abc.Callable[[typing.Any], typing.Any]
) -> collections.abc.Iterator[None]:
    """Replace the output of one step call with `change(output)` inside the block.

    The necessity test uses it: if spoiling a call's output leaves the answer unchanged, the
    answer did not depend on that call.

    Parameters
    ----------
    call_index : int
        The position of the call in the trace, counted from 0.
    change : Callable
        It receives the true output and returns the spoiled one.

    Yields
    ------
    None
        Nothing; steps called in the block see the perturbation.
    """
    token = _perturbation.set((call_index, change))

    try:
        yield

    finally:
        _perturbation.reset(token)


@contextlib.contextmanager
def replacing_step(
    concept_id: str, faulty: collections.abc.Callable[..., typing.Any]
) -> collections.abc.Iterator[None]:
    """Run `faulty` instead of every step bound to `concept_id` inside the block.

    An error rule uses it: the solution keeps all its steps but one, which makes a typical
    mistake. The call is still recorded under its concept.

    Parameters
    ----------
    concept_id : str
        The concept whose steps are replaced.
    faulty : Callable
        It receives the step's arguments and returns the mistaken output.

    Yields
    ------
    None
        Nothing; steps called in the block see the replacement.
    """
    token = _replacement.set((concept_id, faulty))

    try:
        yield

    finally:
        _replacement.reset(token)


def step(
    concept_id: str,
) -> collections.abc.Callable[[collections.abc.Callable[P, R]], collections.abc.Callable[P, R]]:
    """Bind a library step to one graph concept.

    Parameters
    ----------
    concept_id : str
        An exact id from the concept graph.

    Returns
    -------
    Callable
        The decorator. The wrapped step records `concept_id` on each call.

    Raises
    ------
    ValueError
        It raises when `concept_id` is not in the graph.
    """
    if concept_id not in CONCEPTS:
        raise ValueError(f"step bound to unknown concept {concept_id!r}")

    def decorate(fn: collections.abc.Callable[P, R]) -> collections.abc.Callable[P, R]:
        @functools.wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            trace = _active.get()
            if trace is None:
                raise RuntimeError(f"step {fn.__name__} called outside recording()")
            call_index = len(trace)
            trace.append(concept_id)
            replacement = _replacement.get()

            if replacement is not None and replacement[0] == concept_id:
                step_output = replacement[1](*args, **kwargs)

            else:
                step_output = fn(*args, **kwargs)

            perturbation = _perturbation.get()

            if perturbation is not None and perturbation[0] == call_index:
                step_output = perturbation[1](step_output)

            return step_output

        wrapper.concept = concept_id  # type: ignore[attr-defined]

        return wrapper

    return decorate
