# === Stage 4: Редактирование записей ===
# Project: BusRoutes
"""
bus_route_editor.py

Supports editing a single bus route by its identifier.
Only fields that exist on the route and that are allowed to change
are updated. Unknown identifiers and unknown field names are reported.

Standard library only. No imports from other project modules.
"""

# Fields of a route that may be edited. Each entry maps a public
# attribute name to the type used to validate the new value.
EDITABLE_ROUTE_FIELDS = {
    "number": str,
    "time": str,
    "capacity": int,
    "driver": str,
}


def is_valid_route(route):
    """Return True when route looks like a bus route we can edit."""
    return (
        route is not None
        and isinstance(route, dict)
        and "number" in route
        and "time" in route
        and "capacity" in route
        and "driver" in route
    )


def build_lookup(routes):
    """Return a dict mapping route identifier to route record."""
    lookup = {}
    for route in routes:
        if is_valid_route(route):
            lookup[route["number"]] = route
    return lookup


def _validate_value(field, value):
    """Return value when it fits the expected type, otherwise None."""
    expected = EDITABLE_ROUTE_FIELDS.get(field)
    if expected is None:
        return None
    if isinstance(value, bool):
        return None
    if expected is int:
        return int(value)
    return str(value)


def edit_route(routes, identifier, changes):
    """
    Apply changes to the route identified by `identifier`.

    Only fields listed in EDITABLE_ROUTE_FIELDS are considered.
    Values are validated against their expected type.
    Returns a tuple (status, message, updated_route_or_None).
    """
    lookup = build_lookup(routes)
    if identifier not in lookup:
        return ("not_found", "No route with number %r." % (identifier,), None)

    route = lookup[identifier]
    updated = dict(route)

    for field, value in changes.items():
        if field not in EDITABLE_ROUTE_FIELDS:
            return (
                "invalid_field",
                "Field %r is not editable." % (field,),
                None,
            )
        validated = _validate_value(field, value)
        if validated is None:
            return (
                "invalid_value",
                "Value for %r is invalid." % (field,),
                None,
            )
        updated[field] = validated

    return ("updated", None, updated)


def main():
    sample_routes = [
        {
            "number": "A1",
            "time": "07:00",
            "capacity": 30,
            "driver": "Smith",
        },
        {
            "number": "B2",
            "time": "07:30",
            "capacity": 25,
            "driver": "Jones",
        },
    ]

    edits = [
        ("A1", {"driver": "Brown", "capacity": 35}),
        ("A1", {"time": "not-a-time"}),
        ("ZZ", {"driver": "Nobody"}),
        ("A1", {"unknown_field": "value"}),
        ("B2", {"number": "B2"}),
    ]

    for identifier, changes in edits:
        status, message, updated = edit_route(sample_routes, identifier, changes)
        print(status, message)
        if updated is not None:
            print(updated)


if __name__ == "__main__":
    main()
