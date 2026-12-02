#""ШАР ПОКАЗУ (presentation): як результат бачить людина."""

from app.models import AirFryer


def _fmt_avg(value: float | None) -> str:
    return f"{value:.2f} грн" if value is not None else "немає моделей"


def format_report(
    analysis: dict,
    warnings: list[str] | None = None,
) -> str:
    models: list[AirFryer] = analysis["models"]
    avg_1 = analysis["avg_one_heater"]
    avg_2 = analysis["avg_two_heaters"]

    lines = [
        "Моделі за зростанням ціни",
        "-" * 58,
        f"{'Модель':<28} {'Ціна':>8} {'Об’єм':>7} {'Вт':>6} {'Нагрів':>6}",
        "-" * 58,
    ]

    for item in models:
        lines.append(
            f"{item.model:<28} "
            f"{item.price_uah:>8.1f} "
            f"{item.capacity_l:>6.1f}л "
            f"{item.power_w:>6} "
            f"{item.heaters:>6}"
        )

    lines.extend(
        [
            "",
            "Середня вартість за кількістю нагрівачів:",
            f"  - 1 нагрів:  {_fmt_avg(avg_1)}",
            f"  - 2 нагріви: {_fmt_avg(avg_2)}",
        ]
    )

    if warnings:
        lines.append("\nПопередження:")
        lines.extend(f"  - {w}" for w in warnings)

    return "\n".join(lines)