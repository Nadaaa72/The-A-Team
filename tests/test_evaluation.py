import pytest

from src.dispatch import dispatch
from src.knowledge_graph import build_dispatch_ontology
from src.ontology import PRIORITY_RANK
from src.simulation import load_scenario
from src.evaluation import (
    evaluate_routing,
    evaluate_road_closure,
    evaluate_demand,
    evaluate_priorities,
    evaluate_dispatch,
    evaluate_random_dispatch,
    prepare_dispatch_inputs,
    evaluate_assignments,
    inference_trace
)


def find_row(rows, capability):
    # Return the demand row for one capability
    for row in rows:
        if row["capability"] == capability:
            return row

    return None


@pytest.mark.parametrize("name", ["normal", "shortage", "specialist", "road_closure", "competing_resources", "knowledge_intensive"])
def test_routing_returns_both_algorithms(name):
    rows = evaluate_routing(name, iterations=1)

    algorithms = [row["algorithm"] for row in rows]

    assert sorted(algorithms) == ["astar", "dijkstra"]


def test_astar_explores_no_more_nodes_than_dijkstra():
    rows = evaluate_routing("normal", iterations=1)

    nodes = {}

    for row in rows:
        nodes[row["algorithm"]] = row["average_nodes_explored"]

    assert nodes["astar"] <= nodes["dijkstra"]


def test_road_closure_changes_expected_journeys():
    rows = evaluate_road_closure()

    changes = {}

    for row in rows:
        changes[(row["responder"], row["incident"])] = row["extra_minutes"]

    assert changes == {
        ("Ambulance 1", "Incident 2"): 7,
        ("Ambulance 1", "Incident 3"): 7
    }


def test_no_road_closure_means_no_changes():
    rows = evaluate_road_closure("normal", "normal")

    assert rows == []


def test_normal_scenario_has_no_shortage():
    rows = evaluate_demand("normal")

    for row in rows:
        assert row["shortage"] is False


def test_shortage_scenario_is_short_of_als():
    rows = evaluate_demand("shortage")

    als = find_row(rows, "als")
    total = find_row(rows, "all roles")

    assert als["shortage"] is True
    assert total["needed"] == 5
    assert total["responders_able"] == 4


def test_specialist_scenario_is_short_of_fire_suppression():
    rows = evaluate_demand("specialist")

    fire = find_row(rows, "fire_suppression")

    assert fire["needed"] == 3
    assert fire["shortage"] is True


def test_priorities_are_sorted_most_urgent_first():
    rows = evaluate_priorities("shortage")

    ranks = [PRIORITY_RANK[row["priority"]] for row in rows]

    assert ranks == sorted(ranks, reverse=True)
    assert rows[0]["priority"] == "Critical"


def test_priorities_include_every_incident():
    rows = evaluate_priorities("shortage")

    incidents = sorted(row["incident"] for row in rows)

    assert incidents == ["Incident 1", "Incident 2", "Incident 3", "Incident 4", "Incident 5"]


@pytest.mark.parametrize("name", ["normal", "shortage", "specialist", "road_closure", "competing_resources", "knowledge_intensive"])
def test_dispatch_runs_all_algorithms(name):
    rows = evaluate_dispatch(name)

    algorithms = [row["algorithm"] for row in rows]

    assert algorithms == ["csp", "backtracking", "greedy"]


@pytest.mark.parametrize("name", ["normal", "shortage", "specialist", "road_closure", "competing_resources", "knowledge_intensive"])
def test_no_responder_is_double_booked(name):
    for row in evaluate_dispatch(name):
        assert row["double_bookings"] == 0


def test_normal_scenario_is_fully_covered():
    for row in evaluate_dispatch("normal"):
        assert row["coverage_percent"] == 100.0


def test_shortage_scenario_cannot_cover_everything():
    for row in evaluate_dispatch("shortage"):
        assert row["roles_assigned"] < row["roles_needed"]


def test_csp_explores_fewer_nodes_than_plain_backtracking():
    rows = evaluate_dispatch("specialist")

    nodes = {}

    for row in rows:
        nodes[row["algorithm"]] = row["nodes_explored"]

    assert nodes["csp"] <= nodes["backtracking"]


def test_assignments_use_the_right_capability():
    scenario = load_scenario("specialist")
    assessments, responders, travel_times = prepare_dispatch_inputs(scenario)
    ontology = build_dispatch_ontology()

    result = dispatch(assessments, responders, travel_times, algorithm="csp")

    for item in result["assignments"]:
        if item["responder_id"] is not None:
            vehicle_class = responders[item["responder_id"]]["vehicle_class"]
            assert item["capability"] in ontology.capabilities_of_class(vehicle_class)


def test_csp_is_never_worse_than_greedy_on_random_scenarios():
    rows = evaluate_random_dispatch(num_seeds=15)

    for row in rows:
        assert row["winner"] != "greedy better"
        assert row["csp_double_bookings"] == 0
        assert row["greedy_double_bookings"] == 0


def get_algorithm_row(rows, algorithm):
    # Return the result row for one algorithm
    for row in rows:
        if row["algorithm"] == algorithm:
            return row

    return None


def test_competing_resources_csp_beats_greedy():
    rows = evaluate_dispatch("competing_resources")

    csp = get_algorithm_row(rows, "csp")
    greedy = get_algorithm_row(rows, "greedy")

    assert csp["roles_assigned"] == 3
    assert greedy["roles_assigned"] == 2
    assert csp["score"] < greedy["score"]


def test_competing_resources_greedy_sends_ladder_to_wrong_fire():
    scenario = load_scenario("competing_resources")
    assessments, responders, travel_times = prepare_dispatch_inputs(scenario)

    csp = dispatch(assessments, responders, travel_times, algorithm="csp")
    greedy = dispatch(assessments, responders, travel_times, algorithm="greedy")

    csp_ladder = {}
    greedy_ladder = {}

    for item in csp["assignments"]:
        csp_ladder[item["role_id"]] = item["responder_id"]

    for item in greedy["assignments"]:
        greedy_ladder[item["role_id"]] = item["responder_id"]

    # Greedy uses the ladder at the closest fire, so the high-rise gets no ladder
    assert greedy_ladder["Incident 1:fire_suppression#1"] == "Aerial Ladder 1"
    assert greedy_ladder["Incident 2:aerial#1"] is None

    # CSP keeps the ladder for the high-rise fire
    assert csp_ladder["Incident 2:aerial#1"] == "Aerial Ladder 1"


def test_knowledge_intensive_csp_covers_every_critical_role():
    rows = evaluate_dispatch("knowledge_intensive")

    csp = get_algorithm_row(rows, "csp")
    greedy = get_algorithm_row(rows, "greedy")

    assert csp["roles_assigned"] == csp["roles_needed"]
    assert csp["critical_roles_unmet"] == 0
    assert greedy["critical_roles_unmet"] == 1


def test_assignments_include_unmet_roles():
    rows = evaluate_assignments("competing_resources")

    greedy_unmet = []

    for row in rows:
        if row["algorithm"] == "greedy" and row["status"] == "unassigned":
            greedy_unmet.append(row["role_id"])

    assert greedy_unmet == ["Incident 2:aerial#1"]


def test_assignments_cover_every_algorithm_and_role():
    rows = evaluate_assignments("competing_resources")

    # 3 roles for each of the 3 algorithms
    assert len(rows) == 9


def test_inference_trace_shows_reasoning():
    trace = inference_trace("knowledge_intensive")

    assert "Priority: Critical" in trace
    assert "Rules fired" in trace
    assert "Round 1" in trace
    assert "replaced: an ALS unit also provides BLS capability" in trace
