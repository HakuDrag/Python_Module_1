class Plant:
    def __init__(self, name: str, height: float, ageDays: int) -> None:
        self.name = name
        self.height = height
        self.ageDays = ageDays

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.ageDays} days old"
        )

    def grow(self) -> float:
        growth = 0.8
        self.height += growth
        return growth

    def age(self) -> None:
        self.ageDays += 1


if __name__ == "__main__":
    val = 0.0
    rose = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(7):
        print(f"=== Day {i+1} ===")
        val += rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(val, 1)}cm")
