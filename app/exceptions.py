"""Власні винятки програми. Одна назва = один тип проблеми."""



class DataLoadError(Exception):
    """Помилка завантаження або читання файлу даних."""


class InvalidRowError(Exception):
    """Помилка у форматі або значеннях окремого рядка CSV."""


class CalculationError(Exception):
    """Помилка під час обчислення показників."""