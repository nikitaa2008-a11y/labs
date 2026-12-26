import random


class Equipment:
    """Предмет снаряжения."""

    def __init__(self, name, damage=0, defense=0):
        self.name = name
        self.damage = damage
        self.defense = defense

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return isinstance(other, Equipment) and self.name == other.name and self.damage == other.damage and self.defense == other.defense

    def __repr__(self):
        return f"Equipment({self.name!r}, {self.damage}, {self.defense})"


class Character:
    """Базовый персонаж: имя и здоровье."""

    def __init__(self, name, hp):
        self.name = name
        self._hp = hp

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        if value < 0:
            raise ValueError("HP не может быть отрицательным")
        self._hp = value

    def take_damage(self, amount):
        self.hp = self.hp - amount

    def attack(self, target):
        """Базовая атака (переопределяется в наследниках)."""
        target.take_damage(10)

    def __str__(self):
        return f"{self.name} ({self.hp} hp)"


class Player(Character):
    """Игрок с инвентарём и снаряжением."""

    def __init__(self, name="Игрок", hp=100):
        super().__init__(name, hp)
        self.gear = set()

    def add_gear(self, item_name):
        self.gear.add(item_name)

    def attack(self, target):
        """Атака игрока зависит от наличия меча."""
        damage = 30 if "sword" in self.gear else 10
        target.take_damage(damage)
        return damage

    def __str__(self):
        return f"Player {self.name} ({self.hp} hp)"


class Dragon(Character):
    """Дракон. Атакует сильнее, если у цели нет кирасы."""

    def __init__(self, name="Дракон", hp=100):
        super().__init__(name, hp)

    def attack(self, target):
        """Дракон бьёт на 10, если у цели есть кираса, иначе на 30."""
        if isinstance(target, Player) and "armor" in target.gear:
            damage = 10
        else:
            damage = 30
        target.take_damage(damage)
        return damage

    def __str__(self):
        return f"Dragon {self.name} ({self.hp} hp)"


class Room:
    """Комната: имя, описание, направления перехода."""

    def __init__(self, name, description="", exits=None):
        self.name = name
        self.description = description
        self.exits = exits if exits is not None else {}

    def describe(self):
        print(self.description)

    def enter(self, game=None):
        """Базовое действие при входе — просто описание комнаты."""
        self.describe()

    def __str__(self):
        return f"Room({self.name})"


class LairRoom(Room):
    """Логово дракона. При входе/бое запускается бой."""

    def __init__(self, name, description="", exits=None):
        super().__init__(name, description, exits)

    def enter(self, game=None):
        print(self.description)
        print("Дракон угрожающе смотрит на Вас")
        # Бой запускается в Game, если он передан
        if game is not None:
            game.start_fight()

    def __str__(self):
        return f"LairRoom({self.name})"


all_equipment = ["sword", "armor"]
needed_gear = {"sword", "armor"}
low_hp_threshold = 30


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


def gear_upper(gear):
    return [g.upper() for g in gear]