"""Головний сценарій запуску програми аналізу аерофритюрниць."""

from pathlib import Path

from app.config import DATA_FILE
from app.data_loader import load_airfryers
from app.exceptions import CalculationError, DataLoadError
from app.report import format_report
from app.services import analyze_airfryers


def main(csv_path: Path = DATA_FILE) -> int:
    try:
        items, warnings = load_airfryers(csv_path)
        analysis = analyze_airfryers(items)
    except DataLoadError as err:
        print(f"Помилка завантаження даних: {err}")
        return 1
    except CalculationError as err:
        print(f"Помилка під час розрахунків: {err}")
        return 1

    report_text = format_report(analysis, warnings=warnings)
    print(report_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())