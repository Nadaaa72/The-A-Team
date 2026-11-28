import pytest

from src.knowledge_base import EmergencyKnowledgeBase, IncidentReport
from src.sample_network import create_sample_network
from src.travel_matrix import calculate_travel_matrix
from src.simulation import (
    list_scenarios,
    load_scenario,
    create_responders,
    create_incidents,
    available_responders,
    responder_locations,
    incident_locations,
    make_reports,
    close_road,
    create_scenario_graph,
    check_scenario,
    generate_scenario,
    save_scenario
)


def test_all_scenarios_are_listed():
    names = list_scenarios()

    for name in ["normal", "shortage", "specialist", "road_closure", "competing_resources", "knowledge_intensive"]:
        assert name in names


def test_unknown_scenario_raises_error():
    with pytest.raises(ValueError):
        load_scenario("does_not_exist")


@pytest.mark.parametrize("name", ["normal", "shortage", "specialist", "road_closure", "competing_resources", "knowledge_intensive"])
def test_every_scenario_is_valid(name):
    scenario = load_scenario(name)
    graph = create_scenario_graph(scenario)

    assert check_scenario(scenario, graph) == []


def test_create_responders_and_incidents():
    responders = create_responders("normal")
    incidents = create_incidents("normal")

    assert responders["Ambulance 1"]["location"] == "Mater Hospital"
    assert responders["Ambulance 1"]["vehicle_class"] == "als_ambulance"
    assert incidents["Incident 2"]["location"] == "Incident 2 - O'Connell Street"


def test_available_responders_skips_busy_units():
    responders = {
        "Ambulance 1": {"location": "Mater Hospital", "vehicle_class": "als_ambulance", "available": True},
        "Ambulance 2": {"location": "St James's Hospital", "vehicle_class": "bls_ambulance", "available": False}
    }

    result = available_responders(responders)

    assert list(result.keys()) == ["Ambulance 1"]


def test_location_helpers_match_travel_matrix_format():
    responders = create_responders("normal")
    incidents = create_incidents("normal")

    assert responder_locations(responders)["Fire Engine 1"] == "Dublin Fire Brigade HQ"
    assert incident_locations(incidents)["Incident 3"] == "Incident 3 - Rathmines"


def test_travel_matrix_uses_the_same_ids():
    scenario = load_scenario("normal")
    graph = create_scenario_graph(scenario)

    travel_times = calculate_travel_matrix(
        graph,
        responder_locations(scenario["responders"]),
        incident_locations(scenario["incidents"])
    )

    assert set(travel_times.keys()) == set(scenario["responders"].keys())

    for responder_id in travel_times:
        assert set(travel_times[responder_id].keys()) == set(scenario["incidents"].keys())


def test_make_reports_creates_incident_reports():
    reports = make_reports(create_incidents("normal"))

    assert len(reports) == 3

    for report in reports:
        assert isinstance(report, IncidentReport)


def test_cardiac_arrest_is_critical():
    knowledge_base = EmergencyKnowledgeBase()
    reports = make_reports(create_incidents("normal"))

    assessments = {}

    for report in reports:
        assessments[report.incident_id] = knowledge_base.assess(report)

    assert assessments["Incident 2"].priority == "Critical"


def test_shortage_scenario_needs_more_als_than_available():
    scenario = load_scenario("shortage")
    knowledge_base = EmergencyKnowledgeBase()

    als_needed = 0

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)
        als_needed += assessment.capability_counts().get("als", 0)

    als_available = 0

    for details in scenario["responders"].values():
        if details["vehicle_class"] == "als_ambulance":
            als_available += 1

    assert als_needed > als_available


def test_close_road_removes_both_directions():
    graph = create_sample_network()

    new_graph = close_road(graph, "Mater Hospital", "Incident 2 - O'Connell Street")

    assert "Incident 2 - O'Connell Street" not in new_graph.adjacency["Mater Hospital"]
    assert "Mater Hospital" not in new_graph.adjacency["Incident 2 - O'Connell Street"]


def test_close_road_does_not_change_original_graph():
    graph = create_sample_network()

    close_road(graph, "Mater Hospital", "Incident 2 - O'Connell Street")

    assert "Incident 2 - O'Connell Street" in graph.adjacency["Mater Hospital"]


def test_close_road_rejects_missing_road():
    graph = create_sample_network()

    with pytest.raises(ValueError):
        close_road(graph, "Mater Hospital", "Incident 3 - Rathmines")


def test_road_closure_increases_travel_time():
    normal = load_scenario("normal")
    closure = load_scenario("road_closure")

    normal_times = calculate_travel_matrix(
        create_scenario_graph(normal),
        responder_locations(normal["responders"]),
        incident_locations(normal["incidents"])
    )

    closure_times = calculate_travel_matrix(
        create_scenario_graph(closure),
        responder_locations(closure["responders"]),
        incident_locations(closure["incidents"])
    )

    assert normal_times["Ambulance 1"]["Incident 2"] == 5
    assert closure_times["Ambulance 1"]["Incident 2"] == 12


def test_check_scenario_finds_problems():
    graph = create_sample_network()

    bad_scenario = {
        "responders": {
            "Ambulance 1": {"location": "Nowhere", "vehicle_class": "ALS ambulance", "available": True}
        },
        "incidents": {
            "Incident 1": {"location": "Mater Hospital", "report": {"incident_type": "flood"}}
        },
        "closed_roads": []
    }

    problems = check_scenario(bad_scenario, graph)

    assert len(problems) == 3


@pytest.mark.parametrize("seed", range(20))
def test_generated_scenarios_are_valid(seed):
    scenario = generate_scenario(num_incidents=8, num_responders=5, seed=seed)
    graph = create_scenario_graph(scenario)

    assert check_scenario(scenario, graph) == []


def test_generated_scenario_has_requested_size():
    scenario = generate_scenario(num_incidents=6, num_responders=4, seed=1)

    assert len(scenario["incidents"]) == 6
    assert len(scenario["responders"]) == 4


def test_same_seed_gives_same_scenario():
    first = generate_scenario(seed=42)
    second = generate_scenario(seed=42)

    assert first == second


def test_generated_scenario_always_has_als_and_fire_engine():
    scenario = generate_scenario(num_incidents=3, num_responders=2, seed=5)

    classes = [details["vehicle_class"] for details in scenario["responders"].values()]

    assert "als_ambulance" in classes
    assert "fire_engine" in classes


def test_generated_scenario_rejects_zero_incidents():
    with pytest.raises(ValueError):
        generate_scenario(num_incidents=0)


def test_generated_scenario_works_with_knowledge_base_and_routing():
    scenario = generate_scenario(num_incidents=5, num_responders=5, seed=3)
    graph = create_scenario_graph(scenario)
    knowledge_base = EmergencyKnowledgeBase()

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)
        assert assessment.priority in ["Low", "Medium", "High", "Critical"]

    travel_times = calculate_travel_matrix(
        graph,
        responder_locations(scenario["responders"]),
        incident_locations(scenario["incidents"])
    )

    assert set(travel_times.keys()) == set(scenario["responders"].keys())


def test_save_and_load_scenario(monkeypatch, tmp_path):
    # Save into a temporary folder so the real scenarios are not changed
    monkeypatch.setattr("src.simulation.SCENARIO_FOLDER", str(tmp_path))

    scenario = generate_scenario(seed=9)
    save_scenario(scenario, "random_test")

    assert load_scenario("random_test") == scenario


def test_knowledge_intensive_scenario_fires_many_rules():
    scenario = load_scenario("knowledge_intensive")
    knowledge_base = EmergencyKnowledgeBase()

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)

        assert assessment.priority == "Critical"
        assert len(assessment.rules_fired()) >= 15

        # The ALS unit replaces the first BLS requirement (ontology inheritance)
        superseded = [requirement.capability for requirement in assessment.superseded]
        assert superseded == ["bls"]


def test_knowledge_intensive_scenario_needs_specialist_capabilities():
    scenario = load_scenario("knowledge_intensive")
    knowledge_base = EmergencyKnowledgeBase()

    capabilities = set()

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)
        capabilities.update(assessment.capability_counts().keys())

    for capability in ["als", "aerial", "fire_suppression", "hazmat", "rescue_tools"]:
        assert capability in capabilities
