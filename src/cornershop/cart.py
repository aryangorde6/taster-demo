"""A cart in paise, so no price is ever rounded by accident."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Item:
    name: str
    paise: int
    quantity: int = 1

    def __post_init__(self):
        if self.paise < 0 or self.quantity < 1:
            raise ValueError("a price can't be negative, and a quantity is at least 1")

    @property
    def total(self) -> int:
        return self.paise * self.quantity


@dataclass
class Cart:
    items: list[Item] = field(default_factory=list)

    def add(self, name: str, paise: int, quantity: int = 1) -> "Cart":
        self.items.append(Item(name, paise, quantity))
        return self

    def total(self, percent_off: int = 0) -> int:
        if not 0 <= percent_off <= 100:
            raise ValueError("a discount is between 0 and 100 percent")
        full = sum(item.total for item in self.items)
        return full - full * percent_off // 100
