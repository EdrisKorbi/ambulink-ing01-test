"""
AmbuLink PFE Practical Test - ING-01
Intelligent Dispatch and Routing Engine (simplified prototype)

Author: Edris Korbi
Date: December 2026

Run with: python3 main.py
See dispatch_engine/ for the implementation, and README.md for the
reasoning, limits and possible improvements.
"""

from dispatch_engine.assigner import assign_calls
from dispatch_engine.fixtures import build_fixture
from dispatch_engine.report import print_assignments


def main() -> None:
    ambulances, calls = build_fixture()
    assignments = assign_calls(ambulances, calls)
    print_assignments(assignments, calls)


if __name__ == "__main__":
    main()
