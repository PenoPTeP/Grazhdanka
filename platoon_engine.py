from platoon import Platoon


_platoons = {}
_visible = {}


def register_platoon(platoon_id, platoon: Platoon):
    if platoon_id in _platoons:
        raise ValueError(f"Platoon {platoon_id} already exists")

    if not isinstance(platoon, Platoon):
        raise TypeError("platoon must be a Platoon")

    platoon.validate()

    _platoons[platoon_id] = platoon
    _visible[platoon_id] = set()


def get_platoon(platoon_id) -> Platoon:
    return _platoons[platoon_id]


def get_platoons():
    return dict(_platoons)


def get_visible(platoon_id):
    return set(_visible[platoon_id])


def reinforce(platoon_id, men, ammo, machine_guns=0):
    if type(men) is not int or men < 0:
        raise ValueError("men must be a non-negative integer")

    Platoon._check_number("ammo", ammo, minimum=0)

    if type(machine_guns) is not int or machine_guns < 0:
        raise ValueError("machine_guns must be a non-negative integer")

    platoon = get_platoon(platoon_id)

    platoon.strength += men
    platoon.add_ammo_supply(ammo)
    platoon.machine_guns += machine_guns


def _update_movement():
    for platoon in _platoons.values():
        x, y = platoon.position_x_y
        dx, dy = platoon.movement_vector_x_y

        platoon.position_x_y = (x + dx, y + dy)


def _update_visibility():
    # Visibility rules and the Map interface are not finalized.
    # Pairwise visibility calculations will go directly here.
    pass


def tick():
    _update_movement()
    _update_visibility()
