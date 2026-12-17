from dataclasses import dataclass, field
from math import isfinite


@dataclass
class Platoon:
    id: int
    strength: int
    side: str

    ammo: int = 100
    fatigue: int = 0
    ammo_preserve: int = 0

    prof_melee: int = 0
    prof_fire: int = 0

    loss_3hr: int = 0
    loss_6hr: int = 0
    loss_12hr: int = 0
    loss_24hr: int = 0
    loss_48hr: int = 0

    position_x_y: tuple = (0.0, 0.0)
    movement_vector_x_y: tuple = (0.0, 0.0)

    mov_battle_modifier: int = 100

    machine_guns: int = 0
    on_recon: bool = False

    # Raw ammunition supply awaiting conversion.
    _ammo_supply: float = field(default=0.0, init=False, repr=False)

    def __post_init__(self):
        self.validate()

    # Validation

    @staticmethod
    def _check_int(name, value, minimum=0, maximum=None):
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")

        if value < minimum:
            raise ValueError(f"{name} must be at least {minimum}")

        if maximum is not None and value > maximum:
            raise ValueError(f"{name} must not exceed {maximum}")

    @staticmethod
    def _check_number(name, value, minimum=None):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number")

        if not isfinite(value):
            raise ValueError(f"{name} must be finite")

        if minimum is not None and value < minimum:
            raise ValueError(f"{name} must be at least {minimum}")

    @staticmethod
    def _check_vector(name, value):
        if not isinstance(value, (tuple, list)) or len(value) != 2:
            raise ValueError(f"{name} must contain two coordinates")

        for coordinate in value:
            Platoon._check_number(name, coordinate)

        return float(value[0]), float(value[1])

    def validate(self):
        self._check_int("id", self.id)
        self._check_int("strength", self.strength)

        self._check_int("ammo", self.ammo, maximum=100)
        self._check_int("fatigue", self.fatigue, maximum=100)
        self._check_int("ammo_preserve", self.ammo_preserve, maximum=100)

        self._check_int("prof_melee", self.prof_melee, maximum=100)
        self._check_int("prof_fire", self.prof_fire, maximum=100)

        self._check_int(
            "mov_battle_modifier",
            self.mov_battle_modifier,
            maximum=100,
        )

        self._check_int("machine_guns", self.machine_guns)

        for name in (
            "loss_3hr",
            "loss_6hr",
            "loss_12hr",
            "loss_24hr",
            "loss_48hr",
        ):
            self._check_int(name, getattr(self, name))

        self._check_number("_ammo_supply", self._ammo_supply, minimum=0)

        if self.side not in ("red", "white"):
            raise ValueError("side must be 'red' or 'white'")

        if not isinstance(self.on_recon, bool):
            raise TypeError("on_recon must be bool")

        self.position_x_y = self._check_vector(
            "position_x_y",
            self.position_x_y,
        )

        self.movement_vector_x_y = self._check_vector(
            "movement_vector_x_y",
            self.movement_vector_x_y,
        )

    # ID

    def get_id(self):
        return self.id

    # Strength

    def get_strength(self):
        return self.strength

    def set_strength(self, value):
        self._check_int("strength", value)
        self.strength = value

    # Ammunition

    def get_ammo(self):
        return self.ammo

    def set_ammo(self, value):
        self._check_int("ammo", value, maximum=100)
        self.ammo = value

    def add_ammo_supply(self, quantity):
        self._check_number("ammo supply", quantity, minimum=0)
        self._ammo_supply += quantity

    def get_ammo_supply(self):
        return self._ammo_supply

    # Fatigue

    def get_fatigue(self):
        return self.fatigue

    def set_fatigue(self, value):
        self._check_int("fatigue", value, maximum=100)
        self.fatigue = value

    # Position

    def get_position(self):
        return self.position_x_y

    def set_position(self, x, y):
        self.position_x_y = self._check_vector(
            "position_x_y",
            (x, y),
        )

    # Movement

    def get_movement_vector(self):
        return self.movement_vector_x_y

    def set_movement_vector(self, x, y):
        self.movement_vector_x_y = self._check_vector(
            "movement_vector_x_y",
            (x, y),
        )
