import random
import os
import castle
import storage

random.seed(52)


def warn_low_hp():
    for m in castle.low_hp(castle.hp):
        print(f"ВНИМАНИЕ: {m}")


def run_game():
    room = castle.start_room
    castle.hp = castle.start_hp
    castle.dragon_hp = 100
    castle.game_over = False

    gear = set()
    inventory = []
    sword_available = True
    armor_available = True

    # автозагрузка
    # if os.path.exists(storage.save_file):
    #     try:
    #         data = storage.load_game()
    #         room = data["room"]
    #         castle.hp = data["hp"]
    #         castle.dragon_hp = data.get("dragon_hp", 100)
    #         inventory = list(data.get("inventory", []))
    #         gear = set(data.get("equipment", []))
    #         sword_available = "sword" not in gear
    #         armor_available = "armor" not in gear
    #         print("Игра загружена из castle_save.json.")
    #         print()
    #     except (ValueError, OSError) as e:
    #         print(f"Не удалось загрузить сохранение: {e}")
    #         print("Начинаем новую игру.")
    #         print()

    print("Замок дракона")
    print("Соберите доспех и меч, победите дракона")
    print("Введите help для просмотра списка команд")
    print()
    castle.describe(room, sword_available, armor_available)
    warn_low_hp()

    while not castle.game_over:
        command = input("> ").strip().lower()

        if command == "":
            continue

        elif command == "help":
            castle.show_help()

        elif command == "look":
            castle.describe(room, sword_available, armor_available)

        elif command.startswith("go "):
            direction = command[3:].strip().lower()
            old_room = room
            new_room = castle.move(room, direction)

            if new_room == room:
                print(f"Нельзя пройти {direction} из {room}.")
                print()
            else:
                room = new_room
                castle.describe(room, sword_available, armor_available)

                if not ((old_room == "tower" and room == "treasury") or
                        (old_room == "treasury" and room == "tower")):
                    castle.hp = castle.random_event(castle.hp)

                if castle.hp <= 0:
                    print("Вы погибли! Поражение.")
                    castle.game_over = True
                else:
                    warn_low_hp()

        elif command.startswith("take "):
            item = command[5:].strip().lower()
            if room == castle.sword_room and item == castle.sword_name and sword_available:
                sword_available = False
                castle.add_gear(gear, "sword")
                inventory.append("sword")
                print("Вы взяли меч.")
            elif room == castle.armor_room and item == castle.armor_name and armor_available:
                armor_available = False
                castle.add_gear(gear, "armor")
                inventory.append("armor")
                print("Вы взяли кирасу.")
            else:
                print(f"здесь нет предмета {item}.")

        elif command.startswith("use "):
            item = command[4:].strip().lower()
            if item in gear:
                if item == "sword":
                    print("Вы проверяете меч: он наносит 30 урона дракону.")
                elif item == "armor":
                    print("Вы проверяете кирасу: она снижает урон дракона до 10.")
                else:
                    print(f"вы используете {item} (ничего не происходит)")
            else:
                print(f"у Вас нет {item}.")

        elif command == "fight":
            if room != "lair":
                print("тут не с кем сражаться")
            else:
                has_sword = "sword" in gear
                has_armor = "armor" in gear

                attacks = castle.available_attacks(gear)
                print("Доступные атаки:")
                for i in range(len(attacks)):
                    print(f"  {i + 1}. {attacks[i]}")

                choice_str = input("Выберите атаку (1 или 2): ").strip()
                if choice_str == "2":
                    choice = 2
                else:
                    choice = 1

                castle.fight(armor=has_armor, sword=has_sword, attack_choice=choice)

                if not castle.game_over:
                    warn_low_hp()

        elif command == "save":
            storage.save_game(room, castle.hp, castle.dragon_hp, inventory, gear)
            print("Игра сохранена в castle_save.json")

        elif command == "load":
            try:
                data = storage.load_game()
                room = data["room"]
                castle.hp = data["hp"]
                castle.dragon_hp = data.get("dragon_hp", 100)
                inventory = list(data.get("inventory", []))
                gear = set(data.get("equipment", []))
                sword_available = "sword" not in gear
                armor_available = "armor" not in gear
                print("Игра загружена.")
                castle.describe(room, sword_available, armor_available)
                warn_low_hp()
            except (ValueError, OSError) as e:
                print(f"Ошибка загрузки: {e}")

        elif command == "exit":
            print("выход из игры")
            castle.game_over = True

        else:
            print(f"неизвестная команда '{command}', введите help для просмотра доступных команд")

    print()
    print("игра завершена")
    print(f"Собранное снаряжение: {castle.collected_equipment(gear)}")

    missing = castle.missing_equipment(gear)
    if missing:
        print(f"Недостающее снаряжение: {missing}")

    print(f"Доступные атаки: {castle.available_attacks(gear)}")

    msgs = castle.low_hp(castle.hp)
    if msgs:
        print(f"Сообщения о здоровье: {msgs}")



run_game()




    
