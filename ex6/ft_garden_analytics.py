class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def get_grow_calls(self) -> int:
            return self._grow_calls

        def get_age_calls(self) -> int:
            return self._age_calls

        def get_show_calls(self) -> int:
            return self._show_calls

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show"
            )

    def __init__(self, name: str, height: float, ageDays: int) -> None:
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            height = 0.0
        if ageDays < 0:
            print(f"{self._name}: Error, age can't be negative")
            ageDays = 0
        self._height: float = height
        self._ageDays: int = ageDays
        self._stats = self._Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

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
        self._stats.record_grow()
        return growth

    def age(self) -> None:
        self._ageDays += 1
        self._stats.record_age()

    def show(self) -> None:
        self._stats.record_show()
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


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        ageDays: int,
        color: str,
        seeds_count: int = 42,
    ) -> None:
        super().__init__(name, height, ageDays, color)
        self._seeds_per_bloom: int = seeds_count
        self._seeds: int = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._seeds_per_bloom

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, ageDays: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, ageDays)
        self._trunk_diameter: float = trunk_diameter
        self._produceShade: bool = False
        self._shade_calls: int = 0

    def produce_shade(self) -> None:
        if self._produceShade:
            print("Error: Shade has already produced")
        self._produceShade = True
        self._shade_calls += 1

    def get_shade_calls(self) -> int:
        return self._shade_calls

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


def display_plant_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()
    if isinstance(plant, Tree):
        print(f"{plant.get_shade_calls()} shade")


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_plant_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_statistics(rose)

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    oak.show()
    display_plant_statistics(oak)

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_plant_statistics(sunflower)

    print("=== Anonymous")
    anon = Plant.create_anonymous()
    anon.show()
    display_plant_statistics(anon)
