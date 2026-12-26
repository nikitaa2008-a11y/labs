import json
import pytest
import storage


@pytest.mark.parametrize("hp_value,equipment", [
    (100, set()),
    (50, {"sword"}),
    (10, {"sword", "armor"}),
])
def test_save_load_roundtrip(tmp_path, hp_value, equipment):
    path = tmp_path / "castle_save.json"
    storage.save_game("gate", hp_value, 100, [], equipment, path=path)
    data = storage.load_game(path=path)
    assert data["room"] == "gate"
    assert data["hp"] == hp_value
    assert set(data["equipment"]) == equipment


def test_load_broken_file(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{не json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        storage.load_game(path=path)


def test_load_missing_file(tmp_path):
    path = tmp_path / "no_such_file.json"
    with pytest.raises(FileNotFoundError):
        storage.load_game(path=path)


def test_load_wrong_format(tmp_path):
    path = tmp_path / "list.json"
    path.write_text("[1, 2, 3]", encoding="utf-8")
    with pytest.raises(ValueError):
        storage.load_game(path=path)