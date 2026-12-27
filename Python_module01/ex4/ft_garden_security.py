class Plant:

    def __init__(self, name: str, height: float = 0.0,
                 age: int = 0, growth_rate: float = 0.8) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.growth_rate = growth_rate
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return
        self._height = height

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return
        self._age = age

    def grow(self) -> None:
        self.set_height(round(self._height + self.growth_rate, 2))

    def age(self) -> None:
        self.set_age(self._age + 1)

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose.name}: {rose.get_height()}cm, "
          f"{rose.get_age()} days old")
    print()

    rose.set_height(25)
    print(f"Height updated: {rose.get_height()}cm")
    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")
    print()

    rose.set_height(-5)
    print("Height update rejected")
    rose.set_age(-10)
    print("Age update rejected")
    print()

    print(f"Current state: {rose.name}: {rose.get_height()}cm, "
          f"{rose.get_age()} days old")