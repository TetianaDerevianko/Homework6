"""Тести живуть окремо від коду. Запуск з кореня проєкту: python -m pytest -q"""
import pytest

from app.data_loader import parse_row
from app.exceptions import CalculationError, InvalidRowError
from app.models import AirFryer
from app.services import analyze_airfryers, calc_average_price



def test_average_price_by_heaters():
    items = [
        AirFryer("M1", 4.0, 1500, 1, 200, 2000.0),
        AirFryer("M2", 5.0, 1700, 1, 200, 4000.0),
    ]
    assert calc_average_price(items, 1) == 3000.0


def test_negative_power_rejected():
    with pytest.raises(InvalidRowError):
        parse_row(
            {
                "model": "Bad",
                "capacity_l": "4.0",
                "power_w": "-1500",
                "heaters": "1",
                "max_temp_c": "200",
                "price_uah": "3500.0",
            }
        )