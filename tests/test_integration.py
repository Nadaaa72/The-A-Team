
import pytest

from src.integration import run_pipeline
from src.simulation import list_scenarios


# Test resource allocation across all six scenarios
@pytest.mark.parametrize(
    "scenario, total, assigned, unassigned",
    [
        ("normal", 4, 4, 0),
        ("shortage", 5, 3, 2),
        ("specialist", 6, 4, 2),
        ("road_closure", 4, 4, 0),
        ("competing_resources", 3, 3, 0),
        ("knowledge_intensive", 10, 10, 0)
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


# Ensure responders are never assigned twice
@pytest.mark.parametrize(
    "scenario",
    list_scenarios()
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


# Verify that road closures affect routing
def test_road_closure_increases_travel_time():
    normal = run_pipeline("normal")
    closure = run_pipeline("road_closure")

    normal_time = normal["dispatch"]["metrics"]["total_travel_time"]
    closure_time = closure["dispatch"]["metrics"]["total_travel_time"]

    assert closure_time > normal_time


# Verify specialist medical resource allocation
def test_critical_incident_receives_als():
    results = run_pipeline("normal")

    assignments = results["dispatch"]["assignments"]

    assert any(
        assignment["incident_id"] == "Incident 2"
        and assignment["capability"] == "als"
        and assignment["status"] == "assigned"
        for assignment in assignments
    )


# Verify CSP outperforms greedy in competing resources
def test_csp_outperforms_greedy():
    csp = run_pipeline(
        "competing_resources",
        dispatch_algorithm="csp"
    )

    greedy = run_pipeline(
        "competing_resources",
        dispatch_algorithm="greedy"
    )

    csp_metrics = csp["dispatch"]["metrics"]
    greedy_metrics = greedy["dispatch"]["metrics"]

    assert csp_metrics["assigned_requirements"] == 3
    assert greedy_metrics["assigned_requirements"] == 2

    assert csp_metrics["unassigned_requirements"] == 0
    assert greedy_metrics["unassigned_requirements"] == 1


# Verify CSP reserves the specialist aerial ladder
def test_specialist_aerial_allocation():
    results = run_pipeline("competing_resources")

    assignments = results["dispatch"]["assignments"]

    assert any(
        assignment["incident_id"] == "Incident 2"
        and assignment["capability"] == "aerial"
        and assignment["responder_id"] == "Aerial Ladder 1"
        and assignment["status"] == "assigned"
        for assignment in assignments
    )


# Verify multi-step knowledge base reasoning
def test_knowledge_intensive_reasoning():
    results = run_pipeline("knowledge_intensive")

    assessments = [
        assessment.to_dict()
        for assessment in results["assessments"]
    ]

    assert len(assessments) == 2

    assert all(
        assessment["priority"] == "Critical"
        for assessment in assessments
    )

    incident_one = next(
        assessment
        for assessment in assessments
        if assessment["incident_id"] == "Incident 1"
    )

    assert len(incident_one["requirements"]) == 5
    assert incident_one["target_response_minutes"] == 8

    assert len(incident_one["rules_fired"]) >= 18

    assert len(
        incident_one["forward_chaining_rounds"]
    ) - 1 >= 5


# Verify both routing algorithms produce equal travel costs
def test_routing_algorithm_consistency():
    astar = run_pipeline(
        "normal",
        routing_algorithm="astar"
    )

    dijkstra = run_pipeline(
        "normal",
        routing_algorithm="dijkstra"
    )

    assert astar["travel_times"] == dijkstra["travel_times"]
