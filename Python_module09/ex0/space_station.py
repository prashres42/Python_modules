from datetime import datetime
from typing import Optional
from pydantic import Field, BaseModel, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def show_station(station: SpaceStation) -> None:
    status = "Operational" if station.is_operational else "Offline"
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Status: {status}")


def main() -> None:
    print("Space Station Data Validation")
    print("==========================")
    data: dict[str, object] = {
        "station_id": "ISS001",
        "name": "Internation Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:30:00",
    }
    station = SpaceStation.model_validate(data)
    print("Valid Station created:")
    show_station(station)
    print("==========================")

    print("Expected Validation Error: ")
    try:
        SpaceStation(
            station_id="ISS002",
            name="Pratik Space Station",
            crew_size=400,
            power_level=50.0,
            oxygen_level=60.0,
            last_maintenance=datetime(2024, 1, 15, 10, 30),
        )
    except (ValidationError) as error:
        for problem in error.errors():
            print(problem["msg"])


if __name__ == "__main__":
    main()
