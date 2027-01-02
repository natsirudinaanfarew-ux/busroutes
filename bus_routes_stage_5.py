# === Stage 5: Связанная сущность ===
# Project: BusRoutes
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Stop:
    stop_id: str
    name: str
    address: str = ""


@dataclass
class Route:
    route_id: str
    departure_time: str
    capacity: int = 40
    driver: str = ""
    stops: Dict[str, Stop] = field(default_factory=dict)

    def add_stop(self, stop_id: str, name: str, address: str = "") -> "Route":
        self.stops[stop_id] = Stop(stop_id=stop_id, name=name, address=address)
        return self

    def get_stop(self, stop_id: str) -> Stop:
        if stop_id not in self.stops:
            raise KeyError(f"Stop {stop_id} not found on route {self.route_id}")
        return self.stops[stop_id]

    def stop_names(self) -> List[str]:
        return [stop.name for stop in self.stops.values()]

    def __len__(self) -> int:
        return len(self.stops)


def create_route(route_id: str, departure_time: str, capacity: int = 40,
                 driver: str = "") -> Route:
    return Route(route_id=route_id, departure_time=departure_time,
                 capacity=capacity, driver=driver)


def add_stop_to_route(route: Route, stop_id: str, name: str,
                      address: str = "") -> Route:
    return route.add_stop(stop_id, name, address)


def list_stops(route: Route) -> List[Stop]:
    return list(route.stops.values())
