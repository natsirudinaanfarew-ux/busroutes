# === Stage 2: Проверка полей ===
# Project: BusRoutes
def normalize_route_number(raw):
    text = str(raw).strip().upper()
    if not text:
        raise ValueError("Route number must not be empty.")
    cleaned = "".join(ch for ch in text if ch.isalnum())
    if len(cleaned) > 10:
        raise ValueError("Route number is too long.")
    return cleaned


def normalize_time(raw):
    text = str(raw).strip()
    if not text:
        raise ValueError("Time must not be empty.")
    if len(text) != 5 or text[2] != ":":
        raise ValueError("Time must be in HH:MM format, e.g. 08:30.")
    hours = text[:2]
    minutes = text[3:]
    if not (hours.isdigit() and minutes.isdigit()):
        raise ValueError("Time must be in HH:MM format, e.g. 08:30.")
    hour = int(hours)
    minute = int(minutes)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Time must be a valid hour and minute.")
    return f"{hour:02d}:{minute:02d}"


def normalize_capacity(raw):
    text = str(raw).strip()
    if not text:
        raise ValueError("Capacity must not be empty.")
    if not text.lstrip("+-").isdigit():
        raise ValueError("Capacity must be a whole number.")
    value = int(text)
    if value <= 0:
        raise ValueError("Capacity must be greater than zero.")
    return value


def normalize_driver(raw):
    text = str(raw).strip()
    if not text:
        raise ValueError("Driver name must not be empty.")
    if len(text) > 60:
        raise ValueError("Driver name is too long.")
    return text


def validate_route(route):
    if not isinstance(route, dict):
        raise TypeError("Route must be a dictionary.")
    required = ("number", "time", "capacity", "driver")
    missing = [field for field in required if field not in route]
    if missing:
        raise ValueError(f"Route is missing required field(s): {', '.join(missing)}.")
    route["number"] = normalize_route_number(route["number"])
    route["time"] = normalize_time(route["time"])
    route["capacity"] = normalize_capacity(route["capacity"])
    route["driver"] = normalize_driver(route["driver"])
    return route
