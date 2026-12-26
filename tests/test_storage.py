import json
import pytest
import storage


@pytest.mark.parametrize("hp_value,equipment", [
    (100, set()),
    (50, {"sword"}),
    (10, {"sword", "armor"}),
])
def test_save_load_roundtrip(tmp_path, hp_value, equipment):
    mgr = storage.SaveManager(path=tmp_path / "castle_save.json")
    mgr.save("gate", hp_value, 100, [], equipment)
    data = mgr.load()
    assert data["room"] == "gate"
    assert data["hp"] == hp_value
    assert set(data["equipment"]) == equipment


def test_load_broken_file(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{не json", encoding="utf-8")
    mgr = storage.SaveManager(path=path)
    with pytest.raises(json.JSONDecodeError):
        mgr.load()


def test_load_missing_file(tmp_path):
    path = tmp_path / "no_such_file.json"
    mgr = storage.SaveManager(path=path)
    with pytest.raises(FileNotFoundError):
        mgr.load()