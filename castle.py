import random

start_room = "gate"
start_hp = 100
dragon_damage = 30
random_event_chance = 30
stairs_damage = 20
stairs_chance = 10

desc_gate = "|gate| Вы у ворот замка. На севере - двор"
desc_yard = "|yard| Вы во дворе замка. На восток - кузница, запад - башня, север - логово дракона"
desc_forge = "|forge| Вы в кузнице. На западе выход во двор"
desc_tower = "|tower| Вы в башне. Наверху сокровищница, на востоке двор"
desc_treasury = "|treasury| Вы в сокровищнице. Вниз - башня"
desc_lair = "|lair| Вы в логове дракона! Дракон здесь. На юге - двор"

sword_room = "forge"
sword_name = "sword"
sword_desc = "Вы видите на одной из полок старый закаленный меч"

armor_room = "treasury"
armor_name = "armor"
armor_desc = "Вы видите старую кирасу"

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


def describe(room, sword_available=True, armor_available=True):
    if room == "gate":
        print(desc_gate)
    elif room == "yard":
        print(desc_yard)
    elif room == "forge":
        print(desc_forge)
        if sword_available:
            print(sword_desc)
    elif room == "tower":
        print(desc_tower)
    elif room == "treasury":
        print(desc_treasury)
        if armor_available:
            print(armor_desc)
    elif room == "lair":
        print(desc_lair)
        print("Дракон угрожающе смотрит на Вас")
    print()


def move(room, direction):
    global hp

    if room == "gate":
        if direction == "north":
            return "yard"
    elif room == "yard":
        if direction == "south":
            return "gate"
        elif direction == "east":
            return "forge"
        elif direction == "west":
            return "tower"
        elif direction == "north":
            return "lair"
    elif room == "forge":
        if direction == "west":
            return "yard"
    elif room == "tower":
        if direction == "up":
            if random.randint(1, 100) <= stairs_chance:
                print("Лестница обрушилась и вы сильно ушиблись, вы теряете 20 hp")
                hp = hp - stairs_damage
                print(f"Осталось hp:{hp}")
            return "treasury"
        elif direction == "east":
            return "yard"
    elif room == "treasury":
        if direction == "down":
            if random.randint(1, 100) <= stairs_chance:
                print("Лестница обрушилась и вы сильно ушиблись, вы теряете 20 hp")
                hp = hp - stairs_damage
                print(f"Осталось hp:{hp}")
            return "tower"
    elif room == "lair":
        if direction == "south":
            return "yard"

    return room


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
        