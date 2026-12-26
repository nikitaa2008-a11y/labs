import json

save_file = "castle_save.json"

def save_game(room, hp_now, dragon_hp_now, inventory, equipment, path=save_file):
    data = {
        "room": room,
        "hp": hp_now,
        "dragon_hp": dragon_hp_now,
        "inventory": list(inventory),
        "equipment": list(equipment),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return True


def load_game(path=save_file):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, dict):
        raise ValueError("Некорректный формат сохранения: ожидался словарь")
    if "room" not in data or "hp" not in data:
        raise ValueError("В сохранении нет обязательных полей room/hp")

    return data