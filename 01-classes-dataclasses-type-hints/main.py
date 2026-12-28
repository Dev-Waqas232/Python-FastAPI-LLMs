from dataclasses import dataclass, field

from typing import TypeVar, Generic
# Model a Point as a dataclass with x, y; add a method that returns distance to another Point. Make it frozen.


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def distance(self, other: "Point") -> float:
        return ((other.x - self.x)**2 + (other.y - self.y)**2) ** 0.5


@dataclass
class Inventory:
    item: dict[str, int] = field(default_factory=dict)


item_1 = Inventory()
item_2 = Inventory()


item_2.item["item"] = 5

print(item_1.item is item_2.item)


class PlainInventory:
    item: dict[str, int] = {"item": 1}

    def __init__(self, item={}):
        self.item = item


item_1 = PlainInventory()
item_2 = PlainInventory()


item_2.item["item"] = 5

print(item_1.item is item_2.item)


class Shape:
    def area(self):
        pass


@dataclass
class Circle(Shape):
    radius: int

    def area(self):
        return 3.14 * (self.radius ** 2)


@dataclass
class Rectangle(Shape):
    length: int
    width: int

    def area(self):
        return self.length * self.width


def total_area(shapes: list[Shape]) -> float:
    total = 0

    for shape in shapes:
        total += shape.area()
    return total


T = TypeVar("T")


class Stack(Generic[T]):

    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()

    def peek(self) -> T:
        return self.items[-1]
