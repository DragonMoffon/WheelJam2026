class Wheel:
    """
    Reference Wheel Implementation
    """

    def __init__(
        self,
        preferences: tuple[float, ...],
        multipliers: tuple[float, ...],
        base_multiplier: float = 25.0,
        initial_score: int = 50,
    ):
        count: int = min(len(preferences), len(multipliers))

        self.preferences: tuple[float, ...] = preferences[:count]  # trim to match multipliers
        self.actions: list[bool] = [False] * count

        self.multipliers: tuple[float, ...] = multipliers[:count]  # trim to match preferences
        self.base: float = base_multiplier
        self.score: float = initial_score

    @property
    def complete(self) -> bool:
        return all(self.actions)

    def incr(self):
        self.score += 1.0

    def decr(self):
        self.score -= 1.0

    def reset_actions(self):
        self.actions = [False] * len(self.preferences)

    def rotate(self, times: int = 1) -> bool:
        times = times % len(self.preferences)  # N rotations returns to the initial order
        if len(self.preferences) <= 1 or times == 0:
            return False  # can only rotate 2 or more items, and skip no rotations

        # When times is greater than zero the first value(s) are moved to the end.
        # When times is less than zero the last value(s) are moved to the start.
        self.multipliers = (*self.multipliers[times:], *self.multipliers[:times])
        return True  # Successfully rotated Wheel

    def select(self, idx: int, force: bool = False, rotations: int = 1) -> bool:
        if len(self.preferences) <= idx or idx < 0:
            return False  # The idx is not valid
        if self.actions[idx] and not force:
            return False  # The action has already been taken.
        self.actions[idx] = True
        self.score += self.base * self.preferences[idx] * self.multipliers[idx]
        self.rotate(rotations)
        return True  # the Action was successfully taken
