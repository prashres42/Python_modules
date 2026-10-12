def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    test_subjects = ["25", "abc"]
    for values in test_subjects:
        print(f"Input data is '{values}'")
        try:
            result = input_temperature(values)
            print(f"Temperature is now {result}°C")
            print()
        except ValueError as error:
            print(f"Caught input_temperature error:{error}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("== Garden Temperature ===")
    print()
    test_temperature()
