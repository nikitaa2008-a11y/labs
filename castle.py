import random

start_room = "gate"
start_hp = 100
dragon_damage = 30
random_event_chance = 30
stairs_damage = 20
stairs_chance = 10

rooms = ["gate", "yard", "forge", "tower", "treasury", "lair"]

descriptions:dict = {
    "gate": "Вы у ворот замка. На севере - двор",
    "yard": "Вы во дворе замка. На восток - кузница, запад - башня, север - логово дракона",
    "forge": "Вы в кузнице. На западе выход во двор",
    "tower": "Вы в башне. Наверху сокровищница, на востоке двор",
    "treasury": "Вы в сокровищнице. Вниз - башня",
    "lair": "Вы в логове дракона! Дракон здесь. На юге - двор",
}

transitions:dict = {
    "gate": {"north": "yard"},
    "yard": {"south": "gate", "east": "forge", "west": "tower", "north": "lair"},
    "forge": {"west": "yard"},
    "tower": {"up": "treasury", "east": "yard"},
    "treasury": {"down": "tower"},
    "lair": {"south": "yard"},
}

sword_room = "forge"
sword_name = "sword"
sword_desc = "Вы видите на одной из полок старый закаленный меч"

armor_room = "treasury"
armor_name = "armor"
armor_desc = "Вы видите старую кирасу"

needed_gear = {"sword", "armor"}

hp = start_hp
game_over = False

def show_help():
    print("доступные команды:")
    print("use (использовать предмет)")
    print("go <direction> (идти в направлении)")
    print("look (осмотреть помещение на наличие предметов)")
    print("take <sword or armor> (взять предмет)")
    print("fight (доступно в логове дракона)")
    print("exit (выйти из игры)")
    print()


def describe(room, sword_available, armor_available):
    print(descriptions.get(room, "Неизвестная локация"))

    if room == sword_room and sword_available:
        print(sword_desc)
    if room == armor_room and armor_available:
        print(armor_desc)
    if room == "lair":
        print("Дракон угрожающе смотрит на Вас")
    print()


def move(room, direction):
    global hp

    exits = transitions.get(room, {})
    new_room = exits.get(direction)

    if new_room is None:
        return room

    if (room == "tower" and new_room == "treasury") or (room == "treasury" and new_room == "tower"):
        if random.randint(1, 100) <= stairs_chance:
            print("Лестница обрушилась и вы сильно ушиблись, вы теряете 20 hp")
            hp = hp - stairs_damage

    return new_room


def fight(armor=False, sword=False):
    global hp, game_over

    if armor and sword:
        print("Вы даете бой дракону...")
        print("Дракон повержен. Победа!")
        game_over = True
        return hp

    hp = hp - dragon_damage
    print("Дракон атакует Вас!")
    print(f"Вы теряете {dragon_damage} hp")
    print(f"Осталось hp: {hp}.")
    if hp <= 0:
        print("Вы погибли! Поражение.")
        game_over = True
    return hp


def random_event(hp):
    if random.randint(1, 100) <= random_event_chance:
        event = random.randint(1, 2)
        if event == 1:
            print("Рев дракона сотрясает замок, вы теряете 10 hp")
            hp = hp - 10
        elif event == 2:
            print("Вы нашли сундук с целебными травами, вы восстановили 10 hp")
            hp = hp + 10
        print(f"Осталось hp:{hp}")
        print()
    return hp  

def add_gear(gear, g):
    gear.add(g)
    return gear

def has_all(gear, needed):
    return needed.issubset(gear)

def gear_upper(gear):
    return [g.upper() for g in gear]

def rooms_without_lair():
    return [r for r in rooms if r != "lair"]
    