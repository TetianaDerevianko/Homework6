"""МОДЕЛЬ: як виглядає один запис у нашій програмі."""
from dataclasses import dataclass


@dataclass
class AirFryer:
    model: str
    capacity_l: float
    power_w: int
    heaters: int
    max_temp_c: int
    price_uah: float