from collections.abc import Callable
from dataclasses import dataclass
from typing import Generic, Literal, Protocol, TypeAlias, TypeVar, Union

T = TypeVar("T")
U = TypeVar("U")
ErrorCode: TypeAlias = Literal["invalid_input", "calculation_error"]


class ErrorDetails(Protocol):
    @property
    def code(self) -> ErrorCode: ...

    @property
    def message(self) -> str: ...


@dataclass(frozen=True)
class Success(Generic[T]):
    value: T


@dataclass(frozen=True)
class Failure:
    code: ErrorCode
    message: str


Result: TypeAlias = Union[Success[T], Failure]


def map_result(result: Result[T], transform: Callable[[T], U]) -> Result[U]:
    match result:
        case Success(value=value):
            return Success(transform(value))
        case Failure():
            return result


def unwrap_or(result: Result[T], default: T) -> T:
    match result:
        case Success(value=value):
            return value
        case Failure():
            return default
