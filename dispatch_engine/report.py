"""Console report formatting for assignment results."""

from .models import Assignment, EmergencyCall


def print_assignments(assignments: list[Assignment], calls: list[EmergencyCall]) -> None:
    calls_by_id = {c.id: c for c in calls}

    header = f"{'Call':<10}{'Time':<8}{'Priority':<10}{'Ambulance':<12}{'Dist (km)':<12}{'ETA (min)':<10}"
    print(header)
    print("-" * len(header))

    for a in assignments:
        call = calls_by_id[a.call_id]
        amb = a.ambulance_id if a.ambulance_id else "UNASSIGNED"
        dist = f"{a.distance_km}" if a.distance_km is not None else "-"
        eta = f"{a.eta_minutes}" if a.eta_minutes is not None else "-"
        print(f"{a.call_id:<10}{call.time:<8}{call.priority:<10}{amb:<12}{dist:<12}{eta:<10}")

    unassigned = [a for a in assignments if a.ambulance_id is None]
    if unassigned:
        print(
            f"\n{len(unassigned)} call(s) could not be served immediately "
            f"(no ambulance free) and would be queued for a dispatcher."
        )
