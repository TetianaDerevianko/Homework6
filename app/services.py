from app.exceptions import CalculationError
from app.models import AirFryer


def calc_average_price(items: list[AirFryer], heaters_count: int) -> float | None:
    filtered = [item.price_uah for item in items if item.heaters == heaters_count]
    if not filtered:
        return None
    return sum(filtered) / len(filtered)


def analyze_airfryers(items: list[AirFryer]) -> dict:
    if not items:
        raise CalculationError("немає коректних моделей для аналізу")

    sorted_items = sorted(items, key=lambda item: item.price_uah)

    avg_one_heater = calc_average_price(sorted_items, 1)
    avg_two_heaters = calc_average_price(sorted_items, 2)

    return {
        "models": sorted_items,
        "avg_one_heater": avg_one_heater,
        "avg_two_heaters": avg_two_heaters,
    }