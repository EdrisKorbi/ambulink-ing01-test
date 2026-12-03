"""Fictional test data: 5 ambulances, 10 emergency calls."""

from .models import Ambulance, EmergencyCall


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
