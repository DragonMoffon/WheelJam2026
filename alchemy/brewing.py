from dataclasses import dataclass


type Modifiers = tuple[float, float, float, float, float]


@dataclass(frozen=True)
class Ingredient:
    name: str
    price: int
    icon: str  # image source

    # modifiers
    vitalise: float
    charm: float
    dampen: float
    decay: float
    infuse: float

    @property
    def modifiers(self) -> Modifiers:
        return (self.vitalise, self.charm, self.dampen, self.decay, self.infuse)


@dataclass
class InventoryItem:
    ingredient: Ingredient  # What ingredient is this?
    store: float  # How much is in stock?
    contaminant: Ingredient | None = None  # What is contaminating the primary ingredient
    purity: float = 1.0  # What percent of the item is actually
    identified: bool = False  # Is the contaminant known?

    @property
    def modifiers(self) -> Modifiers:
        if self.contaminant is None:
            return self.ingredient.modifiers
        conc = self.purity
        inv = 1.0 - self.purity
        ing = self.ingredient.modifiers
        cont = self.contaminant.modifiers
        return (
            conc * ing[0] + inv * cont[0],
            conc * ing[1] + inv * cont[1],
            conc * ing[2] + inv * cont[2],
            conc * ing[3] + inv * cont[3],
            conc * ing[4] + inv * cont[4],
        )


class ArcaneRetort:
    """
    The vessel in which the potion brewing occurs.
    """

    def __init__(
        self,
        stock: tuple[InventoryItem, ...],
        base: Modifiers,
        doses: tuple[float, ...] | None = None,
        scale: float = 1.0,
    ) -> None:
        self._count: int = len(stock) + 1

        self.stock: tuple[InventoryItem, ...] = stock
        self.result: Modifiers = base
        self.volume: float = 0.0

        self.actions: list[bool] = [False] * self._count

        if doses is None:
            doses = tuple(i / (self._count - 1) for i in range(self._count))
        self.doses: tuple[float, ...] = doses
        self.scale: float = scale

    @property
    def complete(self):
        return all(self.actions)

    def reset_actions(self):
        self.actions = [False] * self._count

    def rotate(self, amount: int = 1) -> bool:
        amount = amount % self._count
        if self._count <= 1 or amount == 0:
            return False  # can only rotate 2 or more items, and skip no rotations

        # When amount is greater than zero the first value(s) are moved to the end.
        # When amount is less than zero the last value(s) are moved to the start.
        self.doses = (*self.doses[amount:], *self.doses[:amount])
        return True  # Successfully rotated Wheel

    def select(self, idx: int, force: bool = False, rotations: int = 1) -> bool:
        if self._count <= idx or idx < 0:
            return False  # The idx is not valid
        if self.actions[idx] and not force:
            return False  # The action has already been taken.
        self.actions[idx] = True

        dose = self.doses[idx]
        self.rotate(rotations)

        if idx == 0:  # Special case of water which lowers every thing.
            # dilution means that for 100% dilution we get 1 part water to 1 part potion
            # 50% dilution means 1 part water to 2 part potion.
            # Like bread hydration.
            # we could treat 75% as 3:4 which is 1:4/3 -> 1:1.3333 -> 1:1/dose
            # and the dilution amount is potion part / total of ratio so 1/dose / (1 + 1/dose)
            dilution = (1 / dose) / (1 + 1 / dose)
            self.result = (
                self.result[0] * dilution,
                self.result[1] * dilution,
                self.result[2] * dilution,
                self.result[3] * dilution,
                self.result[4] * dilution,
            )
            return True

        dose = dose * self.scale  # can only apply scale after water computation
        ingredient = self.stock[idx - 1].modifiers  # idx 0 is distilled aqua so sub 1 idx
        self.result = (
            max(0.0, self.result[0] + dose * ingredient[0]),
            max(0.0, self.result[1] + dose * ingredient[1]),
            max(0.0, self.result[2] + dose * ingredient[2]),
            max(0.0, self.result[3] + dose * ingredient[3]),
            max(0.0, self.result[4] + dose * ingredient[4]),
        )
        return True  # the Action was successfully taken
