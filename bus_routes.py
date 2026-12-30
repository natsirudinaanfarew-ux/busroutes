# === Stage 1: Каркас модуля ===
# Project: BusRoutes
from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class BusRoute:
    number: int
    time: str
    capacity: int
    driver: str
    stops: List[str] = field(default_factory=list)


def sample_routes() -> List[BusRoute]:
    return [
        BusRoute(number=1, time="07:30", capacity=40, driver="Alice"),
        BusRoute(number=2, time="07:45", capacity=30, driver="Bob"),
        BusRoute(number=3, time="08:00", capacity=50, driver="Carol"),
    ]


def main() -> None:
    routes = sample_routes()
    print("BusRoutes schedule")
    print("-" * 30)
    for route in routes:
        print(f"Route {route.number} at {route.time}: "
              f"{route.driver} (capacity {route.capacity})")
    print(f"Total routes: {len(routes)}")


if __name__ == "__main__":
    main()
