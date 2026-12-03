"""
AmbuLink PFE Practical Test - ING-01
Intelligent Dispatch and Routing Engine (simplified prototype)

Author: Edris Korbi
Date: December 2026

Goal
----
Given a fleet of 5 ambulances and 10 emergency calls (fictional coordinates
on a flat grid, in kilometres), assign each call to an ambulance using a
simple, explainable greedy strategy: always send the nearest available
ambulance, respecting two constraints:
    1. An ambulance can only be assigned if it is free at the time of the call.
    2. Higher-priority calls (e.g. cardiac arrest) are processed first.

This is intentionally a baseline, not an optimal solver (see "Limits and
possible improvements" in README.md / the e-mail write-up).
"""

from dataclasses import dataclass, field
from math import hypot
from typing import Optional


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class Ambulance:
    id: str
    x: float
    y: float
    available_at: float = 0.0  # time (minutes) at which it becomes free again
    base_x: float = field(init=False)
    base_y: float = field(init=False)

    def __post_init__(self):
        # Ambulances return to their base position after each mission
        self.base_x = self.x
        self.base_y = self.y


@dataclass
class EmergencyCall:
    id: str
    x: float
    y: float
    time: float       # minute at which the call comes in
    priority: int      # 1 = highest priority (e.g. cardiac arrest), 3 = lowest


@dataclass
class Assignment:
    call_id: str
    ambulance_id: Optional[str]
    distance_km: Optional[float]
    eta_minutes: Optional[float]


# ---------------------------------------------------------------------------
# Constants (fictional, for the test)
# ---------------------------------------------------------------------------

AVG_SPEED_KMH = 40.0          # average ambulance speed in city traffic
ON_SCENE_MINUTES = 15.0       # fixed time spent at the scene before pickup
TRANSPORT_MINUTES = 20.0      # fixed time to transport patient to hospital
# Total "busy" duration = travel to scene + on-scene + transport back


def distance(ax: float, ay: float, bx: float, by: float) -> float:
    """Euclidean distance in km (fictional flat-grid coordinates)."""
    return hypot(ax - bx, ay - by)


def travel_time_minutes(dist_km: float) -> float:
    return (dist_km / AVG_SPEED_KMH) * 60.0


# ---------------------------------------------------------------------------
# Core assignment logic
# ---------------------------------------------------------------------------

def assign_calls(ambulances: list[Ambulance], calls: list[EmergencyCall]) -> list[Assignment]:
    """
    Greedy nearest-available-ambulance assignment.

    Processing order: calls are processed in real-time arrival order (a call
    at time=25 cannot be served before time=25, whatever its priority).
    Priority only breaks ties between calls that arrive at the exact same
    minute, so a cardiac-arrest call is not skipped in favour of a less
    urgent one that happened to arrive a second earlier.

    For each call:
      - Filter ambulances that are free (available_at <= call.time).
      - Pick the nearest one.
      - Update that ambulance's position (now at the call's location) and
        its next availability time.
      - If no ambulance is free, the call is left unassigned (flagged for
        a human dispatcher / queued) rather than wrongly matched.
    """
    results: list[Assignment] = []
    sorted_calls = sorted(calls, key=lambda c: (c.time, c.priority))

    for call in sorted_calls:
        free_ambulances = [a for a in ambulances if a.available_at <= call.time]

        if not free_ambulances:
            results.append(Assignment(call.id, None, None, None))
            continue

        nearest = min(
            free_ambulances,
            key=lambda a: distance(a.x, a.y, call.x, call.y)
        )

        dist_km = distance(nearest.x, nearest.y, call.x, call.y)
        eta = travel_time_minutes(dist_km)

        # Update ambulance state: it travels to the call, spends time on
        # scene, transports the patient, then becomes free again.
        busy_duration = eta + ON_SCENE_MINUTES + TRANSPORT_MINUTES
        nearest.available_at = call.time + busy_duration
        nearest.x = call.x  # simplification: ambulance "ends" its mission near the call site
        nearest.y = call.y

        results.append(Assignment(call.id, nearest.id, round(dist_km, 2), round(eta, 1)))

    return results


# ---------------------------------------------------------------------------
# Fictional test data
# ---------------------------------------------------------------------------

def build_fixture() -> tuple[list[Ambulance], list[EmergencyCall]]:
    ambulances = [
        Ambulance(id="AMB-1", x=0.0, y=0.0),
        Ambulance(id="AMB-2", x=5.0, y=2.0),
        Ambulance(id="AMB-3", x=10.0, y=10.0),
        Ambulance(id="AMB-4", x=2.0, y=8.0),
        Ambulance(id="AMB-5", x=8.0, y=1.0),
    ]

    calls = [
        EmergencyCall(id="CALL-01", x=1.0, y=1.0, time=0, priority=1),
        EmergencyCall(id="CALL-02", x=6.0, y=3.0, time=5, priority=2),
        EmergencyCall(id="CALL-03", x=9.5, y=9.0, time=10, priority=1),
        EmergencyCall(id="CALL-04", x=3.0, y=7.5, time=15, priority=3),
        EmergencyCall(id="CALL-05", x=7.5, y=1.5, time=20, priority=2),
        EmergencyCall(id="CALL-06", x=0.5, y=0.8, time=40, priority=2),
        EmergencyCall(id="CALL-07", x=5.5, y=2.5, time=55, priority=1),
        EmergencyCall(id="CALL-08", x=9.8, y=9.8, time=65, priority=3),
        EmergencyCall(id="CALL-09", x=2.5, y=8.2, time=75, priority=2),
        EmergencyCall(id="CALL-10", x=8.2, y=1.2, time=90, priority=1),
    ]

    return ambulances, calls


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    ambulances, calls = build_fixture()
    assignments = assign_calls(ambulances, calls)

    print(f"{'Call':<10}{'Time':<8}{'Priority':<10}{'Ambulance':<12}{'Dist (km)':<12}{'ETA (min)':<10}")
    print("-" * 62)
    for a in assignments:
        call = next(c for c in calls if c.id == a.call_id)
        amb = a.ambulance_id if a.ambulance_id else "UNASSIGNED"
        dist = f"{a.distance_km}" if a.distance_km is not None else "-"
        eta = f"{a.eta_minutes}" if a.eta_minutes is not None else "-"
        print(f"{a.call_id:<10}{call.time:<8}{call.priority:<10}{amb:<12}{dist:<12}{eta:<10}")

    unassigned = [a for a in assignments if a.ambulance_id is None]
    if unassigned:
        print(f"\n{len(unassigned)} call(s) could not be served immediately "
              f"(no ambulance free) and would be queued for a dispatcher.")


if __name__ == "__main__":
    main()
