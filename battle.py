import platoon_engine


class Battle:
    def __init__(self, platoon_a_id, platoon_b_id):
        if platoon_a_id == platoon_b_id:
            raise ValueError("A platoon cannot fight itself")

        self._platoon_a_id = platoon_a_id
        self._platoon_b_id = platoon_b_id

        self.validate()

        self._attackers = set()

        self._attacker_id = None
        self._defender_id = None

    def validate(self):
        a = platoon_engine.get_platoon(self._platoon_a_id)
        b = platoon_engine.get_platoon(self._platoon_b_id)

        if a.side == b.side:
            raise ValueError("Battle participants must be enemies")

    @property
    def platoon_a_id(self):
        return self._platoon_a_id

    @property
    def platoon_b_id(self):
        return self._platoon_b_id

    @property
    def attackers(self):
        return frozenset(self._attackers)

    @property
    def attacker_id(self):
        return self._attacker_id

    @property
    def defender_id(self):
        return self._defender_id

    def get_platoon_ids(self):
        return self._platoon_a_id, self._platoon_b_id

    def contains(self, platoon_id):
        return platoon_id in (
            self._platoon_a_id,
            self._platoon_b_id,
        )

    def _check_participant(self, platoon_id):
        if not self.contains(platoon_id):
            raise ValueError("Platoon is not part of this battle")

    def get_opponent_id(self, platoon_id):
        self._check_participant(platoon_id)

        if platoon_id == self._platoon_a_id:
            return self._platoon_b_id

        return self._platoon_a_id

    # Attack orders

    def mark_attacker(self, platoon_id):
        self._check_participant(platoon_id)
        self._attackers.add(platoon_id)

    def unmark_attacker(self, platoon_id):
        self._check_participant(platoon_id)
        self._attackers.discard(platoon_id)

    def set_attackers(self, platoon_ids):
        platoon_ids = set(platoon_ids)

        if not platoon_ids.issubset(set(self.get_platoon_ids())):
            raise ValueError("Only battle participants can be attackers")

        self._attackers = platoon_ids

    def clear_attackers(self):
        self._attackers.clear()

    def is_attacker(self, platoon_id):
        self._check_participant(platoon_id)
        return platoon_id in self._attackers

    # Actual roles for the current tick

    def set_roles(self, attacker_id, defender_id):
        self._check_participant(attacker_id)
        self._check_participant(defender_id)

        if attacker_id == defender_id:
            raise ValueError("Attacker and defender must differ")

        self._attacker_id = attacker_id
        self._defender_id = defender_id

    def clear_roles(self):
        self._attacker_id = None
        self._defender_id = None

    # Allow Battle objects to be stored in a set.

    def __eq__(self, other):
        if not isinstance(other, Battle):
            return NotImplemented

        return frozenset(self.get_platoon_ids()) == frozenset(
            other.get_platoon_ids()
        )

    def __hash__(self):
        return hash(frozenset(self.get_platoon_ids()))

    def __repr__(self):
        return (
            f"Battle({self._platoon_a_id!r}, "
            f"{self._platoon_b_id!r})"
        )
