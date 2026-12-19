import castle

def test_add_gear():
    gear = set()
    castle.add_gear(gear, "sword")
    assert "sword" in gear
    assert len(gear) == 1


def test_has_all():
    assert castle.has_all({"sword", "armor"}, {"sword", "armor"}) is True
    assert castle.has_all({"sword"}, {"sword", "armor"}) is False
    assert castle.has_all(set(), {"sword", "armor"}) is False


def test_describe(capsys):
    castle.describe("gate", True, True)
    captured = capsys.readouterr()
    assert "ворот" in captured.out


def test_gear_upper():
    result = castle.gear_upper({"sword", "armor"})
    assert "SWORD" in result
    assert "ARMOR" in result


def test_rooms_without_lair():
    result = castle.rooms_without_lair()
    assert "lair" not in result
    assert len(result) == 5