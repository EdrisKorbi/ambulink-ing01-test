"""
Minimal sanity tests for dispatch.py.
Run with: python3 -m unittest test_dispatch.py
"""

import unittest

from dispatch_engine.assigner import assign_calls
from dispatch_engine.geometry import distance
from dispatch_engine.models import Ambulance, EmergencyCall


class TestDispatchLogic(unittest.TestCase):

    def test_nearest_ambulance_is_chosen(self):
        ambulances = [
            Ambulance(id="A", x=0, y=0),
            Ambulance(id="B", x=10, y=10),
        ]
        calls = [EmergencyCall(id="C1", x=1, y=1, time=0, priority=1)]

        result = assign_calls(ambulances, calls)

        self.assertEqual(result[0].ambulance_id, "A")

    def test_busy_ambulance_is_not_reused_too_soon(self):
        ambulances = [Ambulance(id="A", x=0, y=0)]
        calls = [
            EmergencyCall(id="C1", x=1, y=1, time=0, priority=1),
            EmergencyCall(id="C2", x=1, y=1, time=1, priority=1),  # too soon
        ]

        result = assign_calls(ambulances, calls)

        self.assertEqual(result[0].ambulance_id, "A")
        self.assertIsNone(result[1].ambulance_id)  # no ambulance free yet

    def test_call_served_once_ambulance_frees_up(self):
        ambulances = [Ambulance(id="A", x=0, y=0)]
        calls = [
            EmergencyCall(id="C1", x=1, y=1, time=0, priority=1),
            EmergencyCall(id="C2", x=1, y=1, time=100, priority=1),  # plenty later
        ]

        result = assign_calls(ambulances, calls)

        self.assertEqual(result[0].ambulance_id, "A")
        self.assertEqual(result[1].ambulance_id, "A")

    def test_priority_breaks_ties_at_same_time(self):
        ambulances = [Ambulance(id="A", x=0, y=0)]  # only one ambulance
        calls = [
            EmergencyCall(id="LOW", x=1, y=1, time=0, priority=3),
            EmergencyCall(id="HIGH", x=1, y=1, time=0, priority=1),
        ]

        result = assign_calls(ambulances, calls)
        result_by_id = {r.call_id: r for r in result}

        # The high-priority call must win the only available ambulance
        self.assertEqual(result_by_id["HIGH"].ambulance_id, "A")
        self.assertIsNone(result_by_id["LOW"].ambulance_id)

    def test_distance_function(self):
        self.assertAlmostEqual(distance(0, 0, 3, 4), 5.0)  # 3-4-5 triangle


if __name__ == "__main__":
    unittest.main()
