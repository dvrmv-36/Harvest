"""Расчётные функции приложения."""

NORMS = {
    "Концентраты": 5.0,
    "Сено": 15.0,
    "Силос": 20.0,
}


def calculate_need(feed_type, herd_size, days, calculation_mode="Плановый"):
    """Возвращает (применённый норматив, общую потребность) в центнерах."""
    if feed_type not in NORMS:
        raise ValueError("Неизвестный вид корма.")
    if herd_size <= 0:
        raise ValueError("Поголовье должно быть больше нуля.")
    if days <= 0:
        raise ValueError("Количество дней должно быть больше нуля.")
    if calculation_mode not in ("Плановый", "Фактический"):
        raise ValueError("Неизвестный режим расчёта.")

    norm = NORMS[feed_type]
    if calculation_mode == "Фактический":
        norm *= 0.95
    return norm, herd_size * days * norm
