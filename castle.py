import random

# const

start_room = "gate"
start_hp = 100
dragon_hp = 100
dragon_damage = 30        
random_event_chance = 30
stairs_damage = 20
stairs_chance = 10
low_hp_threshold = 30

# locations

rooms = ["gate", "yard", "forge", "tower", "treasury", "lair"]

descriptions = {
    "gate": "Вы у ворот замка. На севере - двор",
    "yard": "Вы во дворе замка. На восток - кузница, запад - башня, север - логово дракона",
    "forge": "Вы в кузнице. На западе выход во двор",
    "tower": "Вы в башне. Наверху сокровищница, на востоке двор",
    "treasury": "Вы в сокровищнице. Вниз - башня",
    "lair": "Вы в логове дракона! Дракон здесь. На юге - двор",
}

transitions = {
    "gate": {"north": "yard"},
    "yard": {"south": "gate", "east": "forge", "west": "tower", "north": "lair"},
    "forge": {"west": "yard"},
    "tower": {"up": "treasury", "east": "yard"},
    "treasury": {"down": "tower"},
    "lair": {"south": "yard"},
}

# items

sword_room = "forge"
sword_name = "sword"
sword_desc = "Вы видите на одной из полок старый закаленный меч"

armor_room = "treasury"
armor_name = "armor"
armor_desc = "Вы видите старую кирасу"

all_equipment = ["sword", "armor"]
needed_gear = {"sword", "armor"}

# global vars

hp = start_hp
game_over = False


# func

def show_help():
    print("доступные команды:")
    print("use (использовать предмет)")
    print("go <direction> (идти в направлении)")
    print("look (осмотреть помещение на наличие предметов)")
    print("take <sword or armor> (взять предмет)")
    print("fight (доступно в логове дракона)")
    print("save (сохранить игру)")
    print("load (загрузить игру)")
    print("exit (выйти из игры)")
    print()


def describe(room, sword_available=True, armor_available=True):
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


def fight(armor=False, sword=False, attack_choice=0):
    global hp, game_over, dragon_hp

    equipment = set()
    if sword:
        equipment.add("sword")
    if armor:
        equipment.add("armor")

    attacks = available_attacks(equipment)

    if attack_choice == 1:
        # атака
        damage = 30 if sword else 10
        counter = 10 if armor else dragon_damage
    else:
        # защита
        if armor:
            damage = 15          
            counter = 5
        else:
            damage = 5           
            counter = 5

    dragon_hp = dragon_hp - damage
    print(f"Вы наносите дракону {damage} урона. У дракона осталось: {dragon_hp} hp.")

    if dragon_hp <= 0:
        print("Дракон повержен. Победа!")
        game_over = True
        return hp

    hp = hp - counter
    print(f"Дракон атакует Вас! Вы теряете {counter} hp. Осталось hp: {hp}.")

    if hp <= 0:
        print("Вы погибли! Поражение.")
        game_over = True

    return hp


def random_event(hp_now):
    if random.randint(1, 100) <= random_event_chance:
        event = random.randint(1, 2)
        if event == 1:
            print("Рев дракона сотрясает замок, вы теряете 10 hp")
            hp_now = hp_now - 10
        elif event == 2:
            print("Вы нашли сундук с целебными травами, вы восстановили 10 hp")
            hp_now = hp_now + 10
        print(f"Осталось hp:{hp_now}")
        print()
    return hp_now


def add_gear(gear, g):
    gear.add(g)
    return gear


def has_all(gear, needed):
    return needed.issubset(gear)


# lab4

def gear_upper(gear):
    return [g.upper() for g in gear]


def rooms_without_lair():
    return [r for r in rooms if r != "lair"]


# lab5

def collected_equipment(equipment):
    return [item for item in all_equipment if item in equipment]


def missing_equipment(equipment):
    return [item for item in all_equipment if item not in equipment]


def available_attacks(equipment):
    return [
        "Мощный удар мечом" if "sword" in equipment else "Удар кулаком",
        "Блок щитом" if "armor" in equipment else "Уклонение",
    ]


def low_hp(hp_now):
    return [
        "У вас мало здоровья!",
        "Срочно нужно лечение!",
    ] if hp_now < low_hp_threshold else []