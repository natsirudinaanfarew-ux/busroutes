# === Stage 7: Текстовый поиск ===
# Project: BusRoutes
import re


def highlight_matches(text: str, needles: list[str]) -> str:
    """Return text with every occurrence of each needle wrapped in markers.

    The search is case-insensitive.  When several needles overlap, the
    outermost span wins so the result stays unambiguous.
    """
    spans: list[tuple[int, int]] = []
    lowered = text.lower()
    for needle in needles:
        if not needle:
            continue
        for match in re.finditer(re.escape(needle), lowered):
            spans.append((match.start(), match.end()))
    spans.sort()
    merged: list[tuple[int, int]] = []
    for start, end in spans:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))

    if not merged:
        return text

    pieces: list[str] = []
    cursor = 0
    for start, end in merged:
        pieces.append(text[cursor:start])
        pieces.append("[" + text[start:end] + "]")
        cursor = end
    pieces.append(text[cursor:])
    return "".join(pieces)


def find_route_by_text(routes: list[dict], needle: str) -> list[dict]:
    """Return the routes whose human-readable fields contain ``needle``.

    ``needle`` is matched case-insensitively against every field that
    carries readable text (number, time, and driver name).
    """
    lowered = needle.lower()
    matches: list[dict] = []
    for route in routes:
        fields = [
            str(route.get("number", "")).lower(),
            str(route.get("time", "")).lower(),
            str(route.get("driver", "")).lower(),
        ]
        if any(lowered in field for field in fields):
            matches.append(route)
    return matches


def format_route(route: dict) -> str:
    """Render a single route as a human-readable line."""
    return (
        f"Route {route.get('number', '?')} "
        f"at {route.get('time', '?')} "
        f"driver {route.get('driver', '?')} "
        f"capacity {route.get('capacity', '?')}"
    )


def search_routes_text(routes: list[dict], needle: str, marker: str = ">") -> str:
    """Search routes by text and print a highlighted report."""
    matches = find_route_by_text(routes, needle)
    lines = [f"{marker} {needle}"]
    if not matches:
        lines.append("  (no routes found)")
    else:
        for route in matches:
            base = format_route(route)
            lines.append("  " + highlight_matches(base, [needle]))
    return "\n".join(lines)
