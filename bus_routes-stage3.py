# === Stage 3: Хранилище в памяти ===
# Project: BusRoutes
from typing import Dict, List

class BusRoute:
    def __init__(self, route_id: str, departure_time: str, capacity: int, driver: str):
        self.route_id = route_id
        self.departure_time = departure_time
        self.capacity = capacity
        self.driver = driver

    def __repr__(self) -> str:
        return f"BusRoute(id={self.route_id}, time={self.departure_time}, capacity={self.capacity}, driver={self.driver})"


class RouteStore:
    def __init__(self) -> None:
        self._routes: Dict[str, BusRoute] = {}

    def add_route(self, route: BusRoute) -> None:
        if route.route_id in self._routes:
            raise ValueError(f"Route with id {route.route_id} already exists")
        self._routes[route.route_id] = route

    def get_route(self, route_id: str) -> BusRoute:
        if route_id not in self._routes:
            raise KeyError(f"Route with id {route_id} not found")
        return self._routes[route_id]

    def list_routes(self) -> List[BusRoute]:
        return list(self._routes.values())

    def __len__(self) -> int:
        return len(self._routes)
