import pytest
import castle


@pytest.mark.parametrize("equipment,expected", [
    (set(), []),
    ({"sword"}, ["sword"]),
    ({"sword", "armor"}, ["sword", "armor"]),
])
def test_collected_equipment(equipment, expected):
    assert sorted(castle.collected_equipment(equipment)) == sorted(expected)


@pytest.mark.parametrize("equipment,expected", [
    (set(), ["sword", "armor"]),
    ({"sword"}, ["armor"]),
    ({"sword", "armor"}, []),
])
def test_missing_equipment(equipment, expected):
    assert sorted(castle.missing_equipment(equipment)) == sorted(expected)


@pytest.mark.parametrize("equipment,expected_attack", [
    (set(), "Удар кулаком"),
    ({"sword"}, "Мощный удар мечом"),
])
def test_available_attacks(equipment, expected_attack):
    attacks = castle.available_attacks(equipment)
    assert expected_attack in attacks


def test_low_hp_high():
    assert castle.low_hp(100) == []
    assert castle.low_hp(30) == []


def test_low_hp_low():
    assert len(castle.low_hp(10)) > 0
    assert len(castle.low_hp(5)) > 0