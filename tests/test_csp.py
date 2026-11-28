"""Tests for emergency dispatch CSP allocation and greedy allocation algorithms"""

from types import SimpleNamespace
from math import isfinite
import pytest

from src.csp import (
    build_variables,
    build_domains,
    is_consistent,
    forward_check
)

from src.dispatch import dispatch

from src.knowledge_base import (EmergencyKnowledgeBase, Requirement)

from src.knowledge_graph import DISPATCH_ONTOLOGY

from src.simulation import (
    load_scenario,
    make_reports,
    responder_locations,
    incident_locations,
    create_scenario_graph
)

from src.travel_matrix import calculate_travel_matrix

# Create a small assessment for isolated CSP testing
def make_assessment(incident_id, capability, priority="Medium"):
    return SimpleNamespace(
        incident_id=incident_id,
        priority=priority,
        requirements=[Requirement(incident_id, capability, 1)]
    )

# Create a responder for isolated testing
def make_responder(vehicle_class, available=True):
    return {
        "location": "Test Location",
        "vehicle_class": vehicle_class,
        "available": available
    }

# Test that resource requirements become CSP variables
def test_build_variables():
    assessments = [make_assessment("Incident 1", "bls")]
    variables = build_variables(assessments)
    assert len(variables) == 1
    assert variables["Incident 1:bls#1"]["capability"] == "bls"

# Test availability and reachability constraints
def test_domain_constraints():
    assessments = [make_assessment("Incident 1", "bls")]

    responders = {
        "Ambulance 1": make_responder("bls_ambulance"),
        "Ambulance 2": make_responder("bls_ambulance", False),
        "Ambulance 3": make_responder("bls_ambulance"),
        "Fire Engine 1": make_responder("fire_engine")
    }

    travel_times = {
        "Ambulance 1": {"Incident 1": 5},
        "Ambulance 2": {"Incident 1": 3},
        "Ambulance 3": {"Incident 1": float("inf")},
        "Fire Engine 1": {"Incident 1": 2}
    }

    domains = build_domains(
        build_variables(assessments),
        responders,
        travel_times
    )

    assert domains["Incident 1:bls#1"] == ["Ambulance 1",None]

# Test inherited capabilities from Richard's ontology
def test_capability_inheritance():
    assessments = [make_assessment("Incident 1", "bls")]
    responders = {"Ambulance 1": make_responder("als_ambulance")}
    travel_times = {"Ambulance 1": {"Incident 1": 5}}
    domains = build_domains(build_variables(assessments), responders, travel_times
)
    assert "Ambulance 1" in domains["Incident 1:bls#1"]

# Test prevention of double-booking
def test_no_double_booking():
    assignment = {"Incident 1:bls#1": "Ambulance 1"}
    assert not is_consistent("Ambulance 1", assignment)
    assert is_consistent("Ambulance 2", assignment)
    assert is_consistent(None, assignment)

# Test that forward checking does not mutate original domains
def test_forward_checking():
    domains = {
        "role_1": ["Ambulance 1", "Ambulance 2", None],
        "role_2": ["Ambulance 1", "Ambulance 2", None]
    }
    assignment = {"role_1": "Ambulance 1"}
    updated = forward_check(domains,assignment,"Ambulance 1")
    assert "Ambulance 1" not in updated["role_2"]
    assert "Ambulance 1" in domains["role_2"]
    assert None in updated["role_2"]

# Demonstrate why global CSP allocation is useful
def test_csp_outperforms_greedy():
    assessments = [
        make_assessment("Incident 1", "bls"),
        make_assessment("Incident 2", "bls")
    ]
    responders = {
        "Ambulance 1": make_responder("bls_ambulance"),
        "Ambulance 2": make_responder("bls_ambulance")
    }
    travel_times = {
        "Ambulance 1": {"Incident 1": 2, "Incident 2": 3},
        "Ambulance 2": {"Incident 1": 4,"Incident 2": float("inf")}
    }

    csp = dispatch(
        assessments,
        responders,
        travel_times,
        algorithm="csp"
    )

    greedy = dispatch(
        assessments,
        responders,
        travel_times,
        algorithm="greedy"
    )

    assert csp["metrics"]["assigned_requirements"] == 2
    assert greedy["metrics"]["assigned_requirements"] == 1
    assert csp["metrics"]["score"] < greedy["metrics"]["score"]

# Test priority handling during resource shortages
def test_priority_allocation():
    assessments = [
        make_assessment("Incident 1", "bls", "Low"),
        make_assessment("Incident 2", "als", "Critical")
    ]

    responders = {"Ambulance 1": make_responder("als_ambulance")}

    travel_times = {"Ambulance 1": {"Incident 1": 1, "Incident 2": 10}}

    result = dispatch(assessments, responders, travel_times)

    assigned = [
        item for item in result["assignments"]
        if item["responder_id"] is not None
    ]

    assert len(assigned) == 1
    assert assigned[0]["incident_id"] == "Incident 2"

# Test an incident requiring multiple responders
def test_multiple_resource_requirements():
    assessment = SimpleNamespace(
        incident_id="Incident 1",
        priority="High",
        requirements=[
            Requirement("Incident 1", "bls", 1),
            Requirement("Incident 1", "bls", 2)
        ]
    )

    responders = {
        "Ambulance 1": make_responder("bls_ambulance"),
        "Ambulance 2": make_responder("bls_ambulance")
    }

    travel_times = {
        "Ambulance 1": {"Incident 1": 5},
        "Ambulance 2": {"Incident 1": 7}
    }

    result = dispatch([assessment], responders, travel_times)

    assert result["metrics"]["assigned_requirements"] == 2
    assert result["metrics"]["fully_served_incidents"] == 1

# Test shortages when no responders are available
def test_no_responders():
    assessments = [make_assessment("Incident 1", "als")]
    result = dispatch(assessments, {}, {})
    assert result["metrics"]["assigned_requirements"] == 0
    assert result["metrics"]["unassigned_requirements"] == 1

# Test empty inputs
def test_empty_inputs():
    result = dispatch([], {}, {})
    assert result["assignments"] == []
    assert result["metrics"]["total_requirements"] == 0
    assert result["metrics"]["score"] == (0, 0, 0, 0, 0)

# Test the complete integrated AI pipeline
@pytest.mark.parametrize(
    "name",
    ["normal", "shortage", "specialist", "road_closure"]
)
def test_integrated_scenarios(name):
    scenario = load_scenario(name)
    responders = scenario["responders"]
    incidents = scenario["incidents"]

    graph = create_scenario_graph(scenario)
    kb = EmergencyKnowledgeBase()

    assessments = [
        kb.assess(report)
        for report in make_reports(incidents)
    ]

    travel_times = calculate_travel_matrix(
        graph,
        responder_locations(responders),
        incident_locations(incidents)
    )

    results = {}

    for algorithm in ["csp", "backtracking", "greedy"]:
        result = dispatch(
            assessments,
            responders,
            travel_times,
            algorithm=algorithm
        )

        results[algorithm] = result
        used_responders = []

        expected_roles = {
            requirement.role_id
            for assessment in assessments
            for requirement in assessment.requirements
        }

        actual_roles = [
            item["role_id"]
            for item in result["assignments"]
        ]

        assert set(actual_roles) == expected_roles
        assert len(actual_roles) == len(expected_roles)

        for item in result["assignments"]:

            responder_id = item["responder_id"]

            if responder_id is None:
                continue

            used_responders.append(responder_id)

            responder = responders[responder_id]

            assert responder["available"]

            capabilities = (
                DISPATCH_ONTOLOGY.capabilities_of_class(
                    responder["vehicle_class"]
                )
            )

            assert item["capability"] in capabilities

            assert isfinite(
                travel_times[responder_id][item["incident_id"]]
            )

            assert item["travel_time"] == travel_times[
                responder_id
            ][item["incident_id"]]

        assert len(used_responders) == len(
            set(used_responders)
        )

    assert results["csp"]["metrics"]["score"] == (results["backtracking"]["metrics"]["score"])

    assert results["csp"]["metrics"]["score"] <= (results["greedy"]["metrics"]["score"])