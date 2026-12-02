import csv
from pathlib import Path

from app.config import DATA_FILE
from app.exceptions import DataLoadError, InvalidRowError
from app.models import AirFryer


def parse_row(row: dict[str, str]) -> AirFryer:
    try:
        model = row["model"].strip()
        capacity_l = float(row["capacity_l"].strip())
        power_w = int(row["power_w"].strip())
        heaters = int(row["heaters"].strip())
        max_temp_c = int(row["max_temp_c"].strip())
        price_uah = float(row["price_uah"].strip())
    except KeyError as err:
        raise InvalidRowError(f"відсутній стовпець: {err}") from err
    except (ValueError, AttributeError) as err:
        raise InvalidRowError(f"некоректний формат значення: {err}") from err

    if not model:
        raise InvalidRowError("порожня назва моделі")
    if capacity_l < 0 or power_w <= 0 or heaters not in (1, 2) or max_temp_c <= 0 or price_uah < 0:
        raise InvalidRowError(f"значення поза допустимими межами для '{model}'")

    return AirFryer(
        model=model,
        capacity_l=capacity_l,
        power_w=power_w,
        heaters=heaters,
        max_temp_c=max_temp_c,
        price_uah=price_uah,
    )


def load_airfryers(csv_path: Path = DATA_FILE) -> tuple[list[AirFryer], list[str]]:
    try:
        with csv_path.open(mode="r", encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError as err:
        raise DataLoadError(f"Файл не знайдено: {csv_path}") from err

    items: list[AirFryer] = []
    warnings: list[str] = []

    for line_number, row in enumerate(rows, start=2):
        try:
            items.append(parse_row(row))
        except InvalidRowError as err:
            warnings.append(f"рядок {line_number}: {err}, пропущено")

    return items, warnings