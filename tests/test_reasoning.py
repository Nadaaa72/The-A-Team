from src.inference_engine import InferenceEngine, Rule
from src.knowledge_base import EmergencyKnowledgeBase, IncidentReport
from src.knowledge_graph import DISPATCH_ONTOLOGY, KnowledgeGraph
from src import logic_checks


kb = EmergencyKnowledgeBase()


def roles(assessment):
    result = set()

    for requirement in assessment.requirements:
        result.add((requirement.capability, requirement.slot))

    return result


# Priorities and requirements

def test_cardiac_arrest_is_critical_with_als():
    report = IncidentReport(
        "M1", "medical",
        casualties=1,
        symptoms={"cardiac_arrest"}
    )

    assessment = kb.assess(report)

    assert assessment.priority == "Critical"
    assert roles(assessment) == {("als", 1)}
    assert assessment.target_response_minutes == 8


def test_minor_injury_is_low_bls():
    report = IncidentReport(
        "M2", "medical",
        casualties=1,
        symptoms={"minor_injury"}
    )

    assessment = kb.assess(report)

    assert assessment.priority == "Low"
    assert roles(assessment) == {("bls", 1)}


def test_chest_pain_high_with_als():
    report = IncidentReport(
        "M3", "medical",
        casualties=1,
        symptoms={"chest_pain"}
    )

    assessment = kb.assess(report)

    assert assessment.priority == "High"
    assert roles(assessment) == {("als", 1)}
    assert assessment.superseded[0].capability == "bls"


def test_high_rise_fire_chain():
    report = IncidentReport(
        "F1", "fire",
        casualties=2,
        trapped=1,
        hazards={"fire_spread"},
        building_type="high_rise",
        occupied=True,
        fire_size="large"
    )

    assessment = kb.assess(report)

    expected = {
        ("fire_suppression", 1),
        ("fire_suppression", 2),
        ("aerial", 1),
        ("rescue_tools", 1),
        ("als", 1)
    }

    assert assessment.priority == "Critical"
    assert expected <= roles(assessment)
    assert assessment.engine.holds(("life_threat", "F1"))
    assert assessment.engine.holds(("high_occupancy_risk", "F1"))


def test_collision_entrapment_fuel_leak():
    report = IncidentReport(
        "C1", "collision",
        casualties=3,
        trapped=1,
        hazards={"fuel_leak"},
        vehicles_involved=3
    )

    assessment = kb.assess(report)

    expected = {
        ("rescue_tools", 1),
        ("fire_suppression", 1),
        ("als", 1),
        ("bls", 2)
    }

    assert assessment.priority == "Critical"
    assert expected <= roles(assessment)


def test_collision_no_injury_defaults_to_low():
    assessment = kb.assess(IncidentReport("C2", "collision"))

    assert assessment.priority == "Low"

    for capability, slot in roles(assessment):
        assert capability not in ("als", "bls")

    assert "default_priority" in assessment.explain()


def test_collision_road_blocked_medium():
    report = IncidentReport(
        "C3", "collision",
        road_blocked=True
    )

    assessment = kb.assess(report)

    assert assessment.priority == "Medium"


def test_mass_casualty_requirements():
    report = IncidentReport(
        "C4", "collision",
        casualties=7
    )

    assessment = kb.assess(report)

    expected = {
        ("als", 1),
        ("als", 2),
        ("bls", 2),
        ("bls", 3),
        ("bls", 4)
    }

    assert assessment.priority == "Critical"
    assert expected <= roles(assessment)