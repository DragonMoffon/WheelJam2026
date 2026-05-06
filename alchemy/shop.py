from uuid import UUID
from brewing import InventoryItem


class Shop:
    """
    The data for the shop
    """

    def __init__(self) -> None:
        self.name: str
        self.uuid: UUID  # just incase name isn't unique (backups etc)
        self.days_open: int = 0
        self.gold: int = 0
        self.supplies: list[InventoryItem] = []
