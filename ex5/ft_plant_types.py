class Plant:
    def __init__(self, name: str, height: float, ageDays: int) -> None:
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            height = 0.0
        if ageDays < 0:
            print(f"{self._name}: Error, age can't be negative")
            ageDays = 0
        self._height = float(height)
        self._ageDays = int(ageDays)

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(height)

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._ageDays = int(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._ageDays

    def grow(self) -> float:
        growth = 0.8
        self._height += growth
        return growth

    def age(self) -> None:
        self._ageDays += 1

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._ageDays} days old"
        )


class Flower(Plant):
    def __init__(
        self, name: str, height: float, ageDays: int, color: str
    ) -> None:
        super().__init__(name, height, ageDays)
        self._color: str = color
        self._isBloom: bool = False

    def bloom(self) -> None:
        if self._isBloom:
            print("Error: The Flower already bloomed")
        self._isBloom = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._isBloom:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, ageDays: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, ageDays)
        self._trunk_diameter: float = trunk_diameter
        self._produceShade: bool = False

    def produce_shade(self) -> None:
        if self._produceShade:
            print("Error: Shade has already produced")
        self._produceShade = True

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")
        if self._produceShade:
            print(
                f"Tree {self._name} now produces a shade of "
                f"{self._height}cm long and {self._trunk_diameter}cm wide."
            )


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, ageDays: int, harvest_season: str
    ) -> None:
        super().__init__(name, height, ageDays)
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = 0

    def grow(self) -> float:
        growth = super().grow() + 1.3
        self._height += 1.3
        return growth

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    oak.show()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
