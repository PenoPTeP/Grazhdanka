from battle import BattlePlatoon
from platoon import get_range


_battles: list[set[BattlePlatoon]] = []


def get_range_coef(distance):
    if distance < 50:
        return 5.0

    elif distance < 100:
        return 5.0 - 2.0 * (distance - 50) / 50

    elif distance < 1000:
        return 3.0 * (1.0 - (distance - 100) / 900)

    else:
        return 0.0


def resolve_battles():

    incoming_attacks = {}

    for battle in _battles:

        if len(battle) != 2:
            raise ValueError("Every battle must contain exactly two platoons.")

        a, b = sorted(battle, key=lambda p: p.get_id())

        # Get combat stats
        a_attack = a.get_attack()
        b_attack = b.get_attack()

        a_defense = a.get_defense()
        b_defense = b.get_defense()

        a_firepower = a.get_firepower()
        b_firepower = b.get_firepower()

        if a_attack < 0 or b_attack < 0:
            raise ValueError("Attack cannot be negative.")

        if a_defense <= 0 or b_defense <= 0:
            raise ValueError("Defense must be positive.")

        if a_firepower < 0 or b_firepower < 0:
            raise ValueError("Firepower cannot be negative.")

        # Range coefficient
        distance = get_range(a, b)
        coef = get_range_coef(distance)

        # Reduce effectiveness if neither has an attack order
        a_targets_b = a.get_attack_id() == b.get_id()
        b_targets_a = b.get_attack_id() == a.get_id()

        if not a_targets_b and not b_targets_a:
            coef *= 0.5

        # Accumulate incoming attacks
        incoming_attacks[a] = incoming_attacks.get(a, 0.0) + (
            coef * b_firepower * b_attack / a_defense
        )

        incoming_attacks[b] = incoming_attacks.get(b, 0.0) + (
            coef * a_firepower * a_attack / b_defense
        )

    # Apply accumulated attacks
    for platoon, attack in incoming_attacks.items():
        platoon.accumattack(attack)
