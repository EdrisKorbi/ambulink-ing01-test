# AmbuLink PFE Practical Test — ING-01 (Intelligent Dispatch and Routing Engine)

**Candidate:** Edris Korbi

## What this is

A small prototype that assigns 10 fictional emergency calls to a fleet of 5 fictional
ambulances on a flat coordinate grid (kilometres), and estimates an ETA for each.

Run it with:
```
python3 main.py
```
Run the tests with:
```
python3 -m unittest test_dispatch.py -v
```

## Project layout

```
main.py                      # thin entry point
dispatch_engine/
    models.py                 # Ambulance, EmergencyCall, Assignment
    geometry.py                # distance / travel-time helpers
    assigner.py                # the core greedy assignment logic
    fixtures.py                 # fictional 5-ambulance / 10-call dataset
    report.py                   # console table formatting
test_dispatch.py              # unit tests
```

## My logic (criteria, limits, improvements)

**Criteria.** Calls are processed in real-time arrival order, since a call at minute 90
cannot be served before minute 90 regardless of urgency; priority only breaks ties between
calls arriving at the same minute. For each call, I filter ambulances that are actually free
(not still busy on a previous mission) and pick the nearest one by straight-line distance.
Once assigned, that ambulance is marked busy for travel time + 15 min on scene + 20 min
transport, then becomes available again at its new location. If no ambulance is free, the
call is left unassigned rather than force-matched, since in practice it should be queued or
escalated to a human dispatcher.

**Limits.** This is a greedy, single-pass heuristic: it optimises each call in isolation, so
it can make a locally good but globally suboptimal choice (e.g. using up the only nearby
ambulance on a low-priority call just because it arrived first). It uses Euclidean distance,
ignoring real road networks and traffic. It has no real medical-priority weighting beyond a
simple tie-breaker, and no fairness/coverage balancing across the fleet.

**Possible improvements.** Replace the greedy step with a proper assignment optimisation
(e.g. the Hungarian algorithm, or OR-Tools) evaluated over a rolling time window instead of
call-by-call; use real road distances and live ETAs (OSRM, as AmbuLink's own ING-01 spec
mentions); add a priority-weighted cost function instead of a simple tie-break; reposition
idle ambulances proactively based on predicted demand instead of only reacting to calls.
