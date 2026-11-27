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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(
        f"Plant created: {rose._name}: "
        f"{round(rose.get_height(), 1)}cm, {rose.get_age()} days old")

    rose.set_height(25)
    print(f"Height updated: {round(rose.get_height(), 1)}cm")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")

    rose.set_height(-5)
    rose.set_age(-3)

    print(
        f"Current state: {rose._name}: {round(rose.get_height(), 1)}cm, "
        f"{rose.get_age()} days old"
    )
