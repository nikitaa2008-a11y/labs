# storage.py
# Класс SaveManager для сохранения/загрузки JSON. Lab 6.

import json

save_file = "castle_save.json"

class SaveManager:
    def __init__(self, path=save_file):
        self.path = path

    def save(self, room, hp_now, dragon_hp_now, inventory, equipment):
        data = {
            "room": room,
            "hp": hp_now,
            "dragon_hp": dragon_hp_now,
            "inventory": list(inventory),
            "equipment": list(equipment),
        }
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return True

    def load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, dict):
            raise ValueError("Некорректный формат сохранения: ожидался словарь")
        if "room" not in data or "hp" not in data:
            raise ValueError("В сохранении нет обязательных полей room/hp")

        return data