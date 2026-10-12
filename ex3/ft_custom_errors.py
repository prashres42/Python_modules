class GardenError(Exception):
    def __init__(self, message="Unknown plant error") -> None:
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)


def Wilting_error() -> None:
    raise PlantError("The tomato plant is wilting!")


def Empty_tank_error() -> None:
    raise WaterError("Not enough water in the tank!")


def test_errors() -> None:
    print("Testing PlantError...")
    try:
        Wilting_error()
    except PlantError as error:
        print(f"Caught PlantError: {error}")
        print()
    print("Testing WaterError...")
    try:
        Empty_tank_error()
    except WaterError as error:
        print(f"Caught WaterError: {error}")
        print()
    print("Testing catching all garden errors...")
    for test in [Wilting_error, Empty_tank_error]:
        try:
            test()
        except GardenError as error:
            print(f"Caught GardenError: {error}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    test_errors()
    print()
    print("All custom error types work correctly!")
