class Plant:

    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 0.8) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self._height = round(self._height + self.growth_rate, 2)

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


if __name__ == "__main__":
    plants = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365, growth_rate=0.1),
        Plant("Cactus", 5.0, 90, growth_rate=0.05),
        Plant("Sunflower", 80.0, 45, growth_rate=1.5),
        Plant("Fern", 15.0, 120, growth_rate=0.3),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print(f"Created: {plant.name}: {plant._height}cm, "
              f"{plant._age} days old")