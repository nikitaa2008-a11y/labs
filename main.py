import random
import castle

random.seed(52)


def run_game():
    room = castle.start_room
    castle.hp = castle.start_hp
    castle.game_over = False

    gear = set()
    sword_available = True
    armor_available = True

    print("Замок дракона")
    print("Соберите доспех и меч, победите дракона")
    print("Введите help для просмотра списка команд")
    print()
    castle.describe(room, sword_available, armor_available)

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

        elif command.startswith("take "):
            item = command[5:].strip().lower()
            if room == castle.sword_room and item == castle.sword_name and sword_available:
                sword_available = False
                castle.add_gear(gear, "sword")
                print("Вы взяли меч.")
            elif room == castle.armor_room and item == castle.armor_name and armor_available:
                armor_available = False
                castle.add_gear(gear, "armor")
                print("Вы взяли кирасу.")
            else:
                print(f"здесь нет предмета {item}.")

        elif command.startswith("use "):
            item = command[4:].strip().lower()
            if item == castle.sword_name and "sword" in gear:
                print("вы используете меч (ничего не происходит)")
            elif item == castle.armor_name and "armor" in gear:
                print("вы используете кирасу (ничего не происходит)")
            else:
                print(f"у Вас нет {item}.")

        elif command == "fight":
            if room != "lair":
                print("тут не с кем сражаться")
            else:
                has_sword = "sword" in gear
                has_armor = "armor" in gear
                castle.fight(armor=has_armor, sword=has_sword)

        elif command == "exit":
            print("выход из игры")
            castle.game_over = True

        else:
            print(f"неизвестная команда '{command}', введите help для просмотра доступных команд")

    print()
    print("игра завершена")

run_game()





    
