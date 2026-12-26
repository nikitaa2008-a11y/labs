import pytest
import models


def test_equipment_eq():
    assert models.Equipment("sword", 30, 0) == models.Equipment("sword", 30, 0)
    assert models.Equipment("sword", 30, 0) != models.Equipment("armor", 0, 10)


def test_character_str():
    c = models.Character("Тест", 50)
    assert "Тест" in str(c)
    assert "50" in str(c)


def test_hp_encapsulation_setter_negative():
    c = models.Character("Тест", 50)
    with pytest.raises(ValueError):
        c.hp = -10


@pytest.mark.parametrize("attacker_cls,defender_cls,expected_damage", [
    (models.Player, models.Dragon, 10),   # без меча - 10
    (models.Dragon, models.Player, 30),   # без кирасы - 30
])
def test_attack_polymorphism(attacker_cls, defender_cls, expected_damage):
    attacker = attacker_cls()
    defender = defender_cls()
    hp_before = defender.hp
    attacker.attack(defender)
    assert hp_before - defender.hp == expected_damage


def test_lairroom_enter(capsys):
    room = models.LairRoom("lair", "Логово")
    room.enter(game=None)
    captured = capsys.readouterr()
    assert "Логово" in captured.out


def test_generators():
    assert models.collected_equipment({"sword"}) == ["sword"]
    assert sorted(models.missing_equipment({"sword"})) == ["armor"]
    assert "Мощный удар мечом" in models.available_attacks({"sword"})
    assert models.low_hp(100) == []
    assert len(models.low_hp(10)) > 0