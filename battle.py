from dataclasses import dataclass, field
from numbers import Real
import math

from platoon import Platoon


@dataclass(eq=False)
class BattlePlatoon(Platoon):

    attack_id: int | None = None
    defense: float = 0.0
    attack: float = 0.0
    initiative: float = 0.0
    firepower: float = 0.0

    _accum_attack: float = field(default=0.0, init=False, repr=False)

    def __post_init__(self):
        self.validate()

    # Identity

    def __eq__(self, other):
        return self is other

    def __hash__(self):
        return object.__hash__(self)

    # Validation

    @staticmethod
    def _check_number(value, name, minimum=0.0):
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"{name} must be a number")

        if not math.isfinite(value):
            raise ValueError(f"{name} must be finite")

        if value < minimum:
            raise ValueError(f"{name} must be at least {minimum}")

    def validate(self):
        super().validate()

        if self.attack_id is not None:
            if isinstance(self.attack_id, bool) or not isinstance(self.attack_id, int):
                raise TypeError("attack_id must be an integer or None")

        self._check_number(self.defense, "defense", 0.000001)
        self._check_number(self.attack, "attack")
        self._check_number(self.initiative, "initiative")
        self._check_number(self.firepower, "firepower")

    # Attack ID

    def get_attack_id(self):
        return self.attack_id

    def set_attack_id(self, attack_id):
        if attack_id is not None:
            if isinstance(attack_id, bool) or not isinstance(attack_id, int):
                raise TypeError("attack_id must be an integer or None")

        self.attack_id = attack_id

    # Defense

    def get_defense(self):
        return self.defense

    def set_defense(self, defense):
        self._check_number(defense, "defense", 0.000001)
        self.defense = defense

    # Attack

    def get_attack(self):
        return self.attack

    def set_attack(self, attack):
        self._check_number(attack, "attack")
        self.attack = attack

    # Initiative

    def get_initiative(self):
        return self.initiative

    def set_initiative(self, initiative):
        self._check_number(initiative, "initiative")
        self.initiative = initiative

    # Firepower

    def get_firepower(self):
        return self.firepower

    def set_firepower(self, firepower):
        self._check_number(firepower, "firepower")
        self.firepower = firepower

    # Combat stats

    def get_combat_stats(self):
        return {
            "defense": self.defense,
            "attack": self.attack,
            "initiative": self.initiative,
            "firepower": self.firepower
        }

    def set_combat_stats(self, defense, attack, initiative, firepower):
        self._check_number(defense, "defense", 0.000001)
        self._check_number(attack, "attack")
        self._check_number(initiative, "initiative")
        self._check_number(firepower, "firepower")

        self.defense = defense
        self.attack = attack
        self.initiative = initiative
        self.firepower = firepower

    # Accumulated attack

    def accumattack(self, attack):
        self._check_number(attack, "attack")
        self._accum_attack += attack

    def get_accumattack(self):
        return self._accum_attack

    def reset_accumattack(self):
        self._accum_attack = 0.0

    # Dissolution

    def check_dissolution(self):
        pass

    # Combat stat recalculation

    def recompute_combat_stats(self):
        # TODO: Recalculate initiative
        # TODO: Recalculate firepower
        # TODO: Recalculate attack
        # TODO: Recalculate defense
        pass

    # Tick

    def tick(self):
        # 1. Apply accumulated attacks as losses
        self.lost(self._accum_attack)
        self.reset_accumattack()

        # 2. Check dissolution
        self.check_dissolution()

        # 3. Recalculate combat stats
        self.recompute_combat_stats()
