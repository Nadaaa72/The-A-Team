import pytest

from src.ontology import PRIORITY_RANK
from src.evaluation import (
    evaluate_routing,
    evaluate_road_closure,
    evaluate_demand,
    evaluate_priorities
)


def find_row(rows, capability):
    # Return the demand row for one capability
    for row in rows:
        if row["capability"] == capability:
            return row

    return None


@pytest.mark.parametrize("name", ["normal", "shortage", "specialist", "road_closure"])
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
