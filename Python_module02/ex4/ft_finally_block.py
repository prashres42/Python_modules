class GardenError(Exception):
    def __init__(self, message="Unknown plant error") -> None:
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: {plant_name}")
    else:
        print(f"Watering {plant_name} : [OK]")


def test_watering_system(plant_name: list) -> None:
    try:
        for plantname in plant_name:
            water_plant(plantname)
    except PlantError as error:
        print(f"Caught PlantError : {error}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")
        print()


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print("Testing invalid plants...")
    test_watering_system(["Tomato", "lettuce", "Carrots"])
    print("Cleanup always happens, even with errors!")
