def input_temperature(temp_str: str) -> int:
    if int(temp_str) > 40:
        raise ValueError(f"Caught input_temperature error : {temp_str}°C is "
                         f"too hot for plants (max 40°C)")
    elif int(temp_str) < 0:
        raise ValueError(f"Caught input_temperature error : {temp_str}°C is "
                         f"too cold for plants (min 0°C)")
    return int(temp_str)


def test_temperature() -> None:
    test_subjects = ["25", "abc", "100", "-50"]
    for values in test_subjects:
        print(f"Input data is '{values}'")
        try:
            result = input_temperature(values)
            print(f"Temperature is now {result}°C")
            print()
        except ValueError as error:
            print(f"Caught input_temperature error:{error}")
            print()
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("== Garden Temperature Checker===")
    print()
    test_temperature()
