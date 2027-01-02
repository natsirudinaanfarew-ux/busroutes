# === Stage 6: Генерация идентификаторов ===
# Project: BusRoutes
PREFIX = "bus"


def generate_route_id(name: str) -> str:
    """Generate a unique prefixed identifier, checking for collisions."""
    registry = _load_registry()
    candidate = f"{PREFIX}_{name}"
    if candidate in registry:
        counter = 1
        while f"{candidate}_{counter}" in registry:
            counter += 1
        candidate = f"{candidate}_{counter}"
    registry[candidate] = True
    _save_registry(registry)
    return candidate


def generate_stop_id(name: str) -> str:
    """Generate a unique prefixed identifier for a bus stop."""
    return generate_route_id(name)


def _registry_path() -> str:
    import os
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), ".bus_ids.json")


def _load_registry() -> dict:
    import json
    path = _registry_path()
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def _save_registry(registry: dict) -> None:
    import json
    path = _registry_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2)


if __name__ == "__main__":
    r1 = generate_route_id("route")
    r2 = generate_route_id("route")
    r3 = generate_route_id("main")
    print(r1)
    print(r2)
    print(r3)
