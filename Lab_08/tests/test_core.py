import pytest

from core import Failure, Result, Success, map_result, unwrap_or


def test_map_success_changes_value_type() -> None:
    original = Success(7)
    assert map_result(original, str) == Success("7")
    assert original.value == 7


def test_map_failure_does_not_call_transform() -> None:
    result: Result[int] = Failure("invalid_input", "Некоректне значення")

    def unexpected(value: int) -> int:
        pytest.fail(f"Несподіваний виклик з аргументом {value}")

    assert map_result(result, unexpected) is result


def test_unwrap_success_with_zero() -> None:
    assert unwrap_or(Success(0), 5) == 0


def test_unwrap_failure() -> None:
    assert unwrap_or(Failure("calculation_error", "Ділення на нуль"), -1) == -1


def test_nested_result() -> None:
    inner: Result[int] = Failure("invalid_input", "Порожній ввід")
    outer: Result[Result[int]] = Success(inner)
    assert map_result(outer, lambda item: unwrap_or(item, 42)) == Success(42)


def test_none_can_be_a_successful_value() -> None:
    result: Result[int | None] = Success(None)
    assert unwrap_or(result, 42) is None
