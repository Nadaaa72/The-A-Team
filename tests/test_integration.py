import pytest
from src.integration import run_pipeline


@pytest.mark.parametrize(
    "scenario, total, assigned, unassigned",
    [
        ("normal", 4, 4, 0),
        ("shortage", 5, 3, 2),
        ("specialist", 6, 4, 2),
        ("road_closure", 4, 4, 0)
    ]
)
def test_scenario_requirements(
    scenario, total, assigned, unassigned
):
    results = run_pipeline(scenario)
    metrics = results["dispatch"]["metrics"]

    assert metrics["total_requirements"] == total
    assert metrics["assigned_requirements"] == assigned
    assert metrics["unassigned_requirements"] == unassigned


@pytest.mark.parametrize(
    "scenario",
    ["normal", "shortage", "specialist", "road_closure"]
)
def test_no_double_booking(scenario):
    results = run_pipeline(scenario)

    assignments = results["dispatch"]["assignments"]

    assigned_responders = [
        assignment["responder_id"]
        for assignment in assignments
        if assignment["status"] == "assigned"
    ]

    assert len(assigned_responders) == len(
        set(assigned_responders)
    )


def test_road_closure_increases_travel_time():
    normal = run_pipeline("normal")
    closure = run_pipeline("road_closure")

    normal_time = normal["dispatch"]["metrics"]["total_travel_time"]
    closure_time = closure["dispatch"]["metrics"]["total_travel_time"]

    assert closure_time > normal_time


def test_critical_incident_receives_als():
    results = run_pipeline("normal")

    assignments = results["dispatch"]["assignments"]

    assert any(
        assignment["incident_id"] == "Incident 2"
        and assignment["capability"] == "als"
        and assignment["status"] == "assigned"
        for assignment in assignments
    )