from dataclasses import dataclass
from platoon import Platoon


@dataclass(eq=False)
class BattlePlatoon(Platoon):
    attack_id: int | None = None

    defense: float = 0.0
    attack: float = 0.0
    initiative: float = 0.0
    firepower: float = 0.0

    def __post_init__(self):
        self.validate()

    def validate(self):
        super().validate()

        self._validate_attack_id(self.attack_id)

        for name in ("defense", "attack", "initiative", "firepower"):
            self._validate_combat_stat(name, getattr(self, name))

    # Validation

    @staticmethod
    def _validate_attack_id(value):
        if value is not None and type(value) is not int:
            raise TypeError("attack_id must be an integer or None")

    @staticmethod
    def _validate_combat_stat(name, value):
        Platoon._check_number(name, value, minimum=0)

    # Attack ID

    def get_attack_id(self):
        return self.attack_id

    def set_attack_id(self, value):
        self._validate_attack_id(value)
        self.attack_id = value

    # Defense

    def get_defense(self):
        return self.defense

    def set_defense(self, value):
        self._validate_combat_stat("defense", value)
        self.defense = float(value)

    # Attack

    def get_attack(self):
        return self.attack

    def set_attack(self, value):
        self._validate_combat_stat("attack", value)
        self.attack = float(value)

    # Initiative

    def get_initiative(self):
        return self.initiative

    def set_initiative(self, value):
        self._validate_combat_stat("initiative", value)
        self.initiative = float(value)

    # Firepower

    def get_firepower(self):
        return self.firepower

    def set_firepower(self, value):
        self._validate_combat_stat("firepower", value)
        self.firepower = float(value)

    # All combat statistics

    def get_combat_stats(self):
        return {
            "attack": self.attack,
            "defense": self.defense,
            "initiative": self.initiative,
            "firepower": self.firepower,
        }

    def set_combat_stats(
        self,
        attack,
        defense,
        initiative,
        firepower,
    ):
        values = {
            "attack": attack,
            "defense": defense,
            "initiative": initiative,
            "firepower": firepower,
        }

        for name, value in values.items():
            self._validate_combat_stat(name, value)

        self.attack = float(attack)
        self.defense = float(defense)
        self.initiative = float(initiative)
        self.firepower = float(firepower)

    # Identity-based equality and hashing.
    # Required because BattlePlatoon instances are mutable
    # and will be stored in sets.

    def __eq__(self, other):
        return self is other

    def __hash__(self):
        return object.__hash__(self)
