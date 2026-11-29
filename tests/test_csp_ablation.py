"""Check that disabling CSP heuristics preserves feasible optimal scores"""

from math import isfinite
import pytest

from src.csp import solve_csp
from src.csp_ablation import CONFIGURATIONS
from src.evaluation import prepare_dispatch_inputs
from src.knowledge_graph import DISPATCH_ONTOLOGY
from src.simulation import list_scenarios, load_scenario
from src.ontology import PRIORITY_RANK

@pytest.mark.parametrize("name", list_scenarios())
def test_heuristic_configurations_preserve_solution_quality(name):
    assessments, responders, travel_times = prepare_dispatch_inputs(load_scenario(name))
    expected_roles = {
        requirement.role_id: (assessment, requirement)
        for assessment in assessments
        for requirement in assessment.requirements
    }
    scores = []
    for _, mrv, fc in CONFIGURATIONS:
        result = solve_csp(
            assessments, responders, travel_times,
            use_mrv=mrv, use_forward_checking=fc
        )
        assignment = result["assignment"]
        assert result["optimal"] is True
        assert set(assignment) == set(expected_roles)

        assigned = [r for r in assignment.values() if r is not None]
        assert len(assigned) == len(set(assigned))

        # Independently check eligibility and reconstruct the objective
        unmet = {rank: 0 for rank in PRIORITY_RANK.values()}
        weighted_time = 0
        for role_id, responder_id in assignment.items():
            assessment, requirement = expected_roles[role_id]
            rank = PRIORITY_RANK[assessment.priority]
            if responder_id is None:
                unmet[rank] += 1
                continue
            responder = responders[responder_id]
            assert responder["available"]
            assert requirement.capability in DISPATCH_ONTOLOGY.capabilities_of_class(responder["vehicle_class"])
            travel_time = travel_times[responder_id][assessment.incident_id]
            assert isfinite(travel_time) and travel_time >= 0
            weighted_time += rank * travel_time

        expected_score = tuple(unmet[rank] for rank in sorted(unmet, reverse=True)) + (weighted_time,)
        assert result["score"] == expected_score
        scores.append(result["score"])

    # Different optimal assignments are allowed, but their scores must agree
    assert all(score == scores[0] for score in scores)