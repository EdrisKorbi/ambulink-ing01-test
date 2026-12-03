"""
Core assignment logic: greedy nearest-available-ambulance strategy.

Processing order: calls are processed in real-time arrival order (a call
at time=25 cannot be served before time=25, whatever its priority).
Priority only breaks ties between calls arriving at the exact same minute,
so an urgent call is not skipped in favour of a less urgent one that
happened to arrive a second earlier.

This is intentionally a baseline, not an optimal solver — see README.md
for its limits and possible improvements.
"""

from .geometry import distance, travel_time_minutes
from .models import Ambulance, Assignment, EmergencyCall

ON_SCENE_MINUTES = 15.0    # fixed time spent at the scene before pickup
TRANSPORT_MINUTES = 20.0   # fixed time to transport patient to hospital


def assign_calls(
    ambulances: list[Ambulance], calls: list[EmergencyCall]
) -> list[Assignment]:
    """
    For each call (processed in arrival order):
      - Filter ambulances that are free (available_at <= call.time).
      - Pick the nearest one.
      - Update its position and next availability time.
      - If no ambulance is free, leave the call unassigned (to be queued
        for a human dispatcher) rather than force-matched.
    """
    results: list[Assignment] = []
    sorted_calls = sorted(calls, key=lambda c: (c.time, c.priority))

    for call in sorted_calls:
        free_ambulances = [a for a in ambulances if a.available_at <= call.time]

        if not free_ambulances:
            results.append(Assignment(call.id, None, None, None))
            continue

        nearest = min(free_ambulances, key=lambda a: distance(a.x, a.y, call.x, call.y))

        dist_km = distance(nearest.x, nearest.y, call.x, call.y)
        eta = travel_time_minutes(dist_km)

        # Ambulance travels to the call, spends time on scene, transports
        # the patient, then becomes free again at the call's location.
        busy_duration = eta + ON_SCENE_MINUTES + TRANSPORT_MINUTES
        nearest.available_at = call.time + busy_duration
        nearest.x, nearest.y = call.x, call.y

        results.append(Assignment(call.id, nearest.id, round(dist_km, 2), round(eta, 1)))

    return results
