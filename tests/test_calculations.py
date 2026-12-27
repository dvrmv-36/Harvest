import pytest
from calculations import calculate_need


def test_planned_calculation():
    norm, need = calculate_need("Концентраты", 100, 30, "Плановый")
    assert norm == 5.0
    assert need == 15000.0


def test_actual_calculation_reduces_norm_by_five_percent():
    norm, need = calculate_need("Сено", 10, 2, "Фактический")
    assert norm == 14.25
    assert need == 285.0


def test_invalid_herd_size_is_rejected():
    with pytest.raises(ValueError):
        calculate_need("Силос", 0, 10, "Плановый")
