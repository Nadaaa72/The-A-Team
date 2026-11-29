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
    
    # Conflict resolution and validation

def test_conflict_resolution_picks_highest_candidate():
    report = IncidentReport(
        "F2", "fire",
        casualties=1,
        occupied=True,
        fire_size="medium"
    )

    assessment = kb.assess(report)
    levels = set()

    for fact in assessment.engine.query(
        ("priority_candidate", "F2", "?l")
    ):
        levels.add(fact[2])

    assert {"High", "Medium"} <= levels
    assert assessment.priority == "High"
    assert len(assessment.engine.query(("priority", "F2", "?p"))) == 1


def test_priority_updates_on_reassessment():
    report = IncidentReport(
        "F3", "fire",
        fire_size="small"
    )

    assert kb.assess(report).priority == "Medium"

    updated_report = IncidentReport(
        "F3", "fire",
        fire_size="large",
        occupied=True,
        trapped=2
    )

    assert kb.assess(updated_report).priority == "Critical"


def test_prioritise_order():
    reports = [
        IncidentReport("A", "collision"),
        IncidentReport(
            "B", "medical",
            casualties=1,
            symptoms={"cardiac_arrest"}
        )
    ]

    assessments = kb.assess_all(reports)
    ordered = kb.prioritise(assessments)

    assert [assessment.incident_id for assessment in ordered] == ["B", "A"]


def test_report_validation():
    bad_reports = [
        dict(incident_type="flood"),
        dict(incident_type="medical", casualties=0),
        dict(incident_type="fire", fire_size="huge"),
        dict(incident_type="fire", hazards={"lava"}),
        dict(
            incident_type="medical",
            casualties=1,
            symptoms={"sneezing"}
        )
    ]

    for kwargs in bad_reports:
        try:
            IncidentReport("X", **kwargs)
            assert False, "Expected a ValueError for " + str(kwargs)

        except ValueError:
            pass
        
# Explanations

def test_explanation_traces_rules():
    report = IncidentReport(
        "M4", "medical",
        casualties=1,
        symptoms={"unconscious"}
    )

    assessment = kb.assess(report)
    explanation = assessment.explain()

    expected = [
        "priority(M4, Critical)",
        "conflict_resolution",
        "cand_critical_life_threat",
        "life_threat_symptom",
        "symptom(M4, unconscious)",
        "[given]",
        "need(M4, als, 1)"
    ]

    for token in expected:
        assert token in explanation

    assert len(assessment.to_dict()["forward_chaining_rounds"][0]) > 0


# Forward chaining

def test_forward_chaining_rounds_and_fixed_point():
    rules = [
        Rule(
            "r1",
            [("fever", "?p"), ("cough", "?p")],
            [("resp", "?p")]
        ),
        Rule(
            "r2",
            [("resp", "?p"), ("sore_throat", "?p")],
            [("assess", "?p")]
        ),
        Rule(
            "r3",
            [("assess", "?p")],
            [("advice", "?p")]
        )
    ]

    engine = InferenceEngine(rules)

    engine.assert_facts([
        ("fever", "Alice"),
        ("cough", "Alice"),
        ("sore_throat", "Alice")
    ])

    engine.run()

    assert engine.rounds[1] == [("resp", "Alice")]
    assert engine.rounds[2] == [("assess", "Alice")]
    assert engine.rounds[3] == [("advice", "Alice")]
    assert engine.step() == []


def test_missing_fact_means_not_derivable_not_false():
    rule = Rule(
        "r1",
        [("fever", "?p"), ("cough", "?p")],
        [("resp", "?p")]
    )

    engine = InferenceEngine([rule])

    engine.assert_fact(("fever", "Bob"))
    engine.run()

    assert not engine.holds(("resp", "Bob"))
    assert engine.ask(("resp", "Bob")) is None


# Backward proof tracing

def test_backward_chaining_proves_goal():
    report = IncidentReport(
        "F1", "fire",
        casualties=1,
        trapped=1,
        occupied=True,
        building_type="high_rise"
    )

    assessment = kb.assess(report)

    node = assessment.engine.ask(
        ("priority_candidate", "F1", "Critical")
    )

    assert node is not None
    assert node.rule_name.startswith("cand_critical")

    assert assessment.engine.ask(
        ("priority_candidate", "F1", "Low")
    ) is None

    assert assessment.engine.ask(
        ("need", "F1", "aerial", 1)
    ) is not None

    assert assessment.engine.ask(
        ("symptom", "F1", "chest_pain")
    ) is None

    assert "life_threat_trapped_in_fire" in assessment.prove(
        ("life_threat", "F1")
    )


def test_guards_in_rules():
    rule = Rule(
        "multi",
        [("casualties", "?i", "?n")],
        [("multi_casualty", "?i")],
        guards=[("?n", ">=", 3)]
    )

    engine = InferenceEngine([rule])

    engine.assert_facts([
        ("casualties", "A", 2),
        ("casualties", "B", 5)
    ])

    engine.run()

    assert engine.ask(("multi_casualty", "A")) is None
    assert engine.ask(("multi_casualty", "B")) is not None
    
    
# Knowledge graph and ontology

def test_ontology_inheritance_of_capabilities():
    assert DISPATCH_ONTOLOGY.capabilities_of_class(
        "als_ambulance"
    ) == {"als", "bls"}

    assert DISPATCH_ONTOLOGY.capabilities_of_class(
        "aerial_ladder"
    ) == {"aerial", "fire_suppression"}

    assert "vehicle" in DISPATCH_ONTOLOGY.superclasses(
        "aerial_ladder"
    )


def test_kg_select_bfs_and_transitive_location():
    graph = KnowledgeGraph([
        ("Alice", "enrolledIn", "AI101"),
        ("Bob", "enrolledIn", "AI101"),
        ("Charlie", "enrolledIn", "DS201"),
        ("AI101", "taughtBy", "DrSmith"),
        ("DrSmith", "worksAt", "UniversityX")
    ])

    students = []

    for binding in graph.select([
        ("?s", "enrolledIn", "AI101")
    ]):
        students.append(binding["?s"])

    assert sorted(students) == ["Alice", "Bob"]

    answer = graph.select([
        ("Alice", "enrolledIn", "?c"),
        ("?c", "taughtBy", "?t")
    ])

    assert answer == [{"?c": "AI101", "?t": "DrSmith"}]

    path = graph.bfs_path("Alice", "UniversityX")

    assert [triple[1] for triple in path] == [
        "enrolledIn",
        "taughtBy",
        "worksAt"
    ]

    graph.add("Dublin", "locatedIn", "Ireland")
    graph.add("Ireland", "locatedIn", "Europe")

    assert set(graph.reachable(
        "Dublin", "locatedIn"
    )) == {"Ireland", "Europe"}

    assert graph.bfs_path("UniversityX", "Alice") is None


def test_ontology_answers_which_vehicles_can_fill_a_capability():
    graph = DISPATCH_ONTOLOGY.copy()

    graph.add("A1", "instanceOf", "als_ambulance")
    graph.add("A2", "instanceOf", "bls_ambulance")
    graph.add("L1", "instanceOf", "aerial_ladder")
    graph.add("R1", "instanceOf", "rescue_tender")

    assert graph.individuals_providing("bls") == ["A1", "A2"]
    assert graph.individuals_providing("als") == ["A1"]
    assert graph.individuals_providing("fire_suppression") == ["L1"]
    assert graph.individuals_providing("hazmat") == ["R1"]