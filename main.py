# main.py
# Замок дракона — Lab 6. ООП + SaveManager + генераторы.

import random
import models
import storage

random.seed(52)


class Game:
    def __init__(self):
        self.player = models.Player("Игрок", 100)
        self.dragon = models.Dragon("Дракон", 100)
        self.room_name = "gate"
        self.inventory = []
        self.sword_available = True
        self.armor_available = True
        self.game_over = False

        self.rooms = {
            "gate": models.Room("gate", "Вы у ворот замка. На севере - двор", {"north": "yard"}),
            "yard": models.Room(
                "yard",
                "Вы во дворе замка. На восток - кузница, запад - башня, север - логово дракона",
                {"south": "gate", "east": "forge", "west": "tower", "north": "lair"},
            ),
            "forge": models.Room("forge", "Вы в кузнице. На западе выход во двор", {"west": "yard"}),
            "tower": models.Room(
                "tower",
                "Вы в башне. Наверху сокровищница, на востоке двор",
                {"up": "treasury", "east": "yard"},
            ),
            "treasury": models.Room(
                "treasury",
                "Вы в сокровищнице. Вниз - башня",
                {"down": "tower"},
            ),
            "lair": models.LairRoom(
                "lair",
                "Вы в логове дракона! Дракон здесь. На юге - двор",
                {"south": "yard"},
            ),
        }

        self.save_manager = storage.SaveManager()

    def current_room(self):
        return self.rooms[self.room_name]

    def describe_room(self):
        r = self.current_room()
        print(r.description)
        if self.room_name == "forge" and self.sword_available:
            print("Вы видите на одной из полок старый закаленный меч")
        if self.room_name == "treasury" and self.armor_available:
            print("Вы видите старую кирасу")
        if self.room_name == "lair":
            print("Дракон угрожающе смотрит на Вас")
        print()

    def warn_low_hp(self):
        for m in models.low_hp(self.player.hp):
            print(f"ВНИМАНИЕ: {m}")

    def move(self, direction):
        exits = self.current_room().exits
        new_room = exits.get(direction)
        if new_room is None:
            print(f"Нельзя пройти {direction} из {self.room_name}.")
            print()
            return
        old_room = self.room_name
        self.room_name = new_room
        self.describe_room()
        if not ((old_room == "tower" and new_room == "treasury") or
                (old_room == "treasury" and new_room == "tower")):
            self.random_event()
        if self.player.hp <= 0:
            print("Вы погибли! Поражение.")
            self.game_over = True
        else:
            self.warn_low_hp()

    def random_event(self):
        if random.randint(1, 100) <= 30:
            event = random.randint(1, 2)
            if event == 1:
                print("Рев дракона сотрясает замок, вы теряете 10 hp")
                self.player.take_damage(10)
            else:
                print("Вы нашли сундук с целебными травами, вы восстановили 10 hp")
                self.player.hp = self.player.hp + 10
            print(f"Осталось hp:{self.player.hp}")
            print()

    def take(self, item):
        if self.room_name == "forge" and item == "sword" and self.sword_available:
            self.sword_available = False
            self.player.add_gear("sword")
            self.inventory.append("sword")
            print("Вы взяли меч.")
        elif self.room_name == "treasury" and item == "armor" and self.armor_available:
            self.armor_available = False
            self.player.add_gear("armor")
            self.inventory.append("armor")
            print("Вы взяли кирасу.")
        else:
            print(f"здесь нет предмета {item}.")

    def use(self, item):
        if item in self.player.gear:
            if item == "sword":
                print("Вы проверяете меч: он наносит 30 урона дракону.")
            elif item == "armor":
                print("Вы проверяете кирасу: она снижает урон дракона до 10.")
        else:
            print(f"у Вас нет {item}.")

    def start_fight(self):
        if self.room_name != "lair":
            print("тут не с кем сражаться")
            return

        attacks = models.available_attacks(self.player.gear)
        print("Доступные атаки:")
        for i, a in enumerate(attacks, 1):
            print(f"  {i}. {a}")
        choice = input("Выберите атаку (1 или 2): ").strip()
        choice_num = 2 if choice == "2" else 1

        # Полиморфизм: игрок атакует дракона, дракон — игрока
        chosen = attacks[choice_num - 1]
        print(f"Вы применяете: {chosen}")

        if choice_num == 1:
            dmg = self.player.attack(self.dragon)
        else:
            if "armor" in self.player.gear:
                dmg = 15
                self.dragon.take_damage(dmg)
            else:
                dmg = 5
                self.dragon.take_damage(dmg)

        print(f"Вы наносите дракону {dmg} урона. У дракона осталось: {self.dragon.hp} hp.")
        if self.dragon.hp <= 0:
            print("Дракон повержен. Победа!")
            self.game_over = True
            return

        # Дракон отвечает (полиморфно)
        if choice_num == 2 and "armor" not in self.player.gear:
            counter = 5
            self.player.take_damage(counter)
        else:
            counter = self.dragon.attack(self.player)

        print(f"Дракон атакует Вас! Вы теряете {counter} hp. Осталось hp: {self.player.hp}.")
        if self.player.hp <= 0:
            print("Вы погибли! Поражение.")
            self.game_over = True
        else:
            self.warn_low_hp()

    def save(self):
        self.save_manager.save(
            self.room_name,
            self.player.hp,
            self.dragon.hp,
            self.inventory,
            self.player.gear,
        )
        print("Игра сохранена в castle_save.json")

    def load(self):
        try:
            data = self.save_manager.load()
            self.room_name = data["room"]
            self.player.hp = data["hp"]
            self.dragon.hp = data.get("dragon_hp", 100)
            self.inventory = list(data.get("inventory", []))
            self.player.gear = set(data.get("equipment", []))
            self.sword_available = "sword" not in self.player.gear
            self.armor_available = "armor" not in self.player.gear
            print("Игра загружена.")
            self.describe_room()
            self.warn_low_hp()
        except (ValueError, OSError) as e:
            print(f"Ошибка загрузки: {e}")

    def run(self):
        print("Замок дракона")
        print("Соберите доспех и меч, победите дракона")
        print("Введите help для просмотра списка команд")
        print()
        self.describe_room()
        self.warn_low_hp()

        while not self.game_over:
            command = input("> ").strip().lower()
            if command == "":
                continue
            elif command == "help":
                print("доступные команды:")
                print("use, go <direction>, look, take <sword/armor>, fight, save, load, exit")
                print()
            elif command == "look":
                self.describe_room()
            elif command.startswith("go "):
                direction = command[3:].strip().lower()
                self.move(direction)
            elif command.startswith("take "):
                item = command[5:].strip().lower()
                self.take(item)
            elif command.startswith("use "):
                item = command[4:].strip().lower()
                self.use(item)
            elif command == "fight":
                self.start_fight()
            elif command == "save":
                self.save()
            elif command == "load":
                self.load()
            elif command == "exit":
                print("выход из игры")
                self.game_over = True
            else:
                print(f"неизвестная команда '{command}', введите help")

        print()
        print("игра завершена")
        print(f"Собранное снаряжение: {models.collected_equipment(self.player.gear)}")
        missing = models.missing_equipment(self.player.gear)
        if missing:
            print(f"Недостающее снаряжение: {missing}")
        print(f"Доступные атаки: {models.available_attacks(self.player.gear)}")
        msgs = models.low_hp(self.player.hp)
        if msgs:
            print(f"Сообщения о здоровье: {msgs}")



Game().run()




    
