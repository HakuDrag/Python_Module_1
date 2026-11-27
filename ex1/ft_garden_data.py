class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 60, 10)
    sun = Plant("Sunflower", 60, 10)
    cac = Plant("Cactus", 60, 10)
    print("=== Garden Plant Registry ===")
    rose.show()
    sun.show()
    cac.show()
