from core import ErrorDetails, Failure, Success, map_result, unwrap_or


def run() -> None:
    mapped = map_result(Success(5), lambda value: value * 2)
    failure = Failure("calculation_error", "Ділення на нуль")
    details: ErrorDetails = failure
    print(f"Успішний результат після перетворення: {unwrap_or(mapped, 0)}")
    print(f"Помилка [{details.code}]: {details.message}")
    print(f"Значення за замовчуванням: {unwrap_or(failure, 0)}")
