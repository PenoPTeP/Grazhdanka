from random import random
from math import isfinite

import platoon_engine

from battle import Battle


_battles: set[Battle] = set()


def get_battles():
    return frozenset(_battles)


def _choose_attacker(a_stats, b_stats):
    a_initiative = a_stats["initiative"]
    b_initiative = b_stats["initiative"]

    total = a_initiative + b_initiative

    if total == 0:
        return "a" if random() < 0.5 else "b"

    roll = random() * total

    if roll < a_initiative:
        return "a"

    return "b"


def _validate_combat_stats(stats):
    required = ("firepower", "attack", "defense", "initiative")

    if not isinstance(stats, dict):
        raise TypeError("Combat-stat calculation must return a dictionary")

    for name in required:
        if name not in stats:
            raise ValueError(f"Missing combat stat: {name}")

        value = stats[name]

        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not isfinite(value)
            or value < 0
        ):
            raise ValueError(f"Invalid combat stat: {name}")


def _calculate_losses(firepower, loss_factor):
    # Fractional casualties are truncated.
    return int(firepower * loss_factor)


def resolve_battles(update_combat_stats, loss_factor):
    if not callable(update_combat_stats):
        raise TypeError("update_combat_stats must be callable")

    if (
        isinstance(loss_factor, bool)
        or not isinstance(loss_factor, (int, float))
        or not isfinite(loss_factor)
        or loss_factor < 0
    ):
        raise ValueError("loss_factor must be a non-negative finite number")

    losses = {}
    involved = set()

    for battle in _battles:
        a_id, b_id = battle.get_platoon_ids()

        # A platoon can fight only one enemy per tick.
        if a_id in involved or b_id in involved:
            raise ValueError(
                "A platoon cannot participate in multiple battles per tick"
            )

        involved.add(a_id)
        involved.add(b_id)

        a = platoon_engine.get_platoon(a_id)
        b = platoon_engine.get_platoon(b_id)

        battle.validate()
        battle.clear_roles()

        if a.strength <= 0 or b.strength <= 0:
            continue

        a_has_order = battle.is_attacker(a_id)
        b_has_order = battle.is_attacker(b_id)

        # Both sides spend less ammunition if neither has an attack order.
        ammo_spent_ratio = (
            0.5 if not a_has_order and not b_has_order else 1.0
        )

        # Calculate current combat stats.
        # This callback also handles ammunition expenditure.
        a_stats = update_combat_stats(a, ammo_spent_ratio)
        b_stats = update_combat_stats(b, ammo_spent_ratio)

        _validate_combat_stats(a_stats)
        _validate_combat_stats(b_stats)

        a.validate()
        b.validate()

        # Choose attacker and defender.
        if a_has_order and not b_has_order:
            attacker = a
            defender = b
            attacker_stats = a_stats
            defender_stats = b_stats

        elif b_has_order and not a_has_order:
            attacker = b
            defender = a
            attacker_stats = b_stats
            defender_stats = a_stats

        else:
            selected = _choose_attacker(a_stats, b_stats)

            if selected == "a":
                attacker = a
                defender = b
                attacker_stats = a_stats
                defender_stats = b_stats
            else:
                attacker = b
                defender = a
                attacker_stats = b_stats
                defender_stats = a_stats

        attacker_id = a_id if attacker is a else b_id
        defender_id = b_id if attacker is a else a_id

        battle.set_roles(attacker_id, defender_id)

        # Prevent division by zero.
        if attacker_stats["attack"] <= 0:
            raise ValueError("Attacker attack must be positive")

        if defender_stats["defense"] <= 0:
            raise ValueError("Defender defense must be positive")

        if defender_stats["attack"] <= 0:
            raise ValueError("Defender attack must be positive")

        # Effective firepower.
        attacker_firepower = (
            attacker_stats["firepower"]
            * attacker_stats["attack"]
            / defender_stats["defense"]
        )

        defender_firepower = (
            defender_stats["firepower"]
            * defender_stats["defense"]
            / attacker_stats["attack"]
        )

        # Calculate casualties for both sides.
        defender_losses = _calculate_losses(
            attacker_firepower,
            loss_factor,
        )

        attacker_losses = _calculate_losses(
            defender_firepower,
            loss_factor,
        )

        losses[defender_id] = (
            losses.get(defender_id, 0) + defender_losses
        )

        losses[attacker_id] = (
            losses.get(attacker_id, 0) + attacker_losses
        )

    # Apply losses after all battles have been resolved.
    for platoon_id, amount in losses.items():
        platoon = platoon_engine.get_platoon(platoon_id)
        platoon.strength = max(0, platoon.strength - amount)

    return losses
