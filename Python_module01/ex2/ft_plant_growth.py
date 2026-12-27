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
    rose = Plant("Rose", 25.0, 30, growth_rate=0.8)

    print("=== Garden Plant Growth ===")
    rose.show()

    starting_height = rose._height
    for day in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {day} ===")
        rose.show()

    total_growth = round(rose._height - starting_height, 2)
    print(f"Growth this week: {total_growth}cm")