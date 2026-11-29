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
    a = kb.assess(IncidentReport("M1", "medical", casualties=1, symptoms={"cardiac_arrest"}))
    assert a.priority == "Critical"
    assert roles(a) == {("als", 1)}
    assert a.target_response_minutes == 8


def test_minor_injury_is_low_bls():
    a = kb.assess(IncidentReport("M2", "medical", casualties=1, symptoms={"minor_injury"}))
    assert a.priority == "Low"
    assert roles(a) == {("bls", 1)}


def test_chest_pain_high_with_als():
    a = kb.assess(IncidentReport("M3", "medical", casualties=1, symptoms={"chest_pain"}))
    assert a.priority == "High"
    assert roles(a) == {("als", 1)}
    assert a.superseded[0].capability == "bls"


def test_high_rise_fire_chain():
    a = kb.assess(IncidentReport("F1", "fire", casualties=2, trapped=1,
                                 hazards={"fire_spread"}, building_type="high_rise",
                                 occupied=True, fire_size="large"))

    expected = {("fire_suppression", 1), ("fire_suppression", 2),
                ("aerial", 1), ("rescue_tools", 1), ("als", 1)}

    assert a.priority == "Critical"
    assert expected <= roles(a)
    assert a.engine.holds(("life_threat", "F1"))
    assert a.engine.holds(("high_occupancy_risk", "F1"))


def test_collision_entrapment_fuel_leak():
    a = kb.assess(IncidentReport("C1", "collision", casualties=3, trapped=1,
                                 hazards={"fuel_leak"}, vehicles_involved=3))

    expected = {("rescue_tools", 1), ("fire_suppression", 1),
                ("als", 1), ("bls", 2)}

    assert a.priority == "Critical"
    assert expected <= roles(a)


def test_collision_no_injury_defaults_to_low():
    a = kb.assess(IncidentReport("C2", "collision"))
    assert a.priority == "Low"

    for capability, slot in roles(a):
        assert capability not in ("als", "bls")

    assert "default_priority" in a.explain()


def test_collision_road_blocked_medium():
    a = kb.assess(IncidentReport("C3", "collision", road_blocked=True))
    assert a.priority == "Medium"


def test_mass_casualty_requirements():
    a = kb.assess(IncidentReport("C4", "collision", casualties=7))
    expected = {("als", 1), ("als", 2), ("bls", 2), ("bls", 3), ("bls", 4)}

    assert a.priority == "Critical"
    assert expected <= roles(a)


# Conflict resolution and validation

def test_conflict_resolution_picks_highest_candidate():
    a = kb.assess(IncidentReport("F2", "fire", casualties=1,
                                 occupied=True, fire_size="medium"))

    levels = set()
    for fact in a.engine.query(("priority_candidate", "F2", "?l")):
        levels.add(fact[2])

    assert {"High", "Medium"} <= levels
    assert a.priority == "High"
    assert len(a.engine.query(("priority", "F2", "?p"))) == 1


def test_priority_updates_on_reassessment():
    report = IncidentReport("F3", "fire", fire_size="small")
    assert kb.assess(report).priority == "Medium"

    updated = IncidentReport("F3", "fire", fire_size="large", occupied=True, trapped=2)
    assert kb.assess(updated).priority == "Critical"


def test_prioritise_order():
    reports = [
        IncidentReport("A", "collision"),
        IncidentReport("B", "medical", casualties=1, symptoms={"cardiac_arrest"})
    ]

    assessments = kb.assess_all(reports)
    ordered = kb.prioritise(assessments)

    assert [a.incident_id for a in ordered] == ["B", "A"]


def test_report_validation():
    bad_reports = [
        dict(incident_type="flood"),
        dict(incident_type="medical", casualties=0),
        dict(incident_type="fire", fire_size="huge"),
        dict(incident_type="fire", hazards={"lava"}),
        dict(incident_type="medical", casualties=1, symptoms={"sneezing"})
    ]

    for kwargs in bad_reports:
        try:
            IncidentReport("X", **kwargs)
            assert False, "Expected a ValueError for " + str(kwargs)
        except ValueError:
            pass


# Explanations

def test_explanation_traces_rules():
    a = kb.assess(IncidentReport("M4", "medical", casualties=1, symptoms={"unconscious"}))
    explanation = a.explain()

    expected = [
        "priority(M4, Critical)", "conflict_resolution",
        "cand_critical_life_threat", "life_threat_symptom",
        "symptom(M4, unconscious)", "[given]", "need(M4, als, 1)"
    ]

    for token in expected:
        assert token in explanation

    assert len(a.to_dict()["forward_chaining_rounds"][0]) > 0


# Forward chaining

def test_forward_chaining_rounds_and_fixed_point():
    rules = [
        Rule("r1", [("fever", "?p"), ("cough", "?p")], [("resp", "?p")]),
        Rule("r2", [("resp", "?p"), ("sore_throat", "?p")], [("assess", "?p")]),
        Rule("r3", [("assess", "?p")], [("advice", "?p")])
    ]

    engine = InferenceEngine(rules)
    engine.assert_facts([("fever", "Alice"), ("cough", "Alice"), ("sore_throat", "Alice")])
    engine.run()

    assert engine.rounds[1] == [("resp", "Alice")]
    assert engine.rounds[2] == [("assess", "Alice")]
    assert engine.rounds[3] == [("advice", "Alice")]
    assert engine.step() == []


def test_missing_fact_means_not_derivable_not_false():
    rule = Rule("r1", [("fever", "?p"), ("cough", "?p")], [("resp", "?p")])
    engine = InferenceEngine([rule])

    engine.assert_fact(("fever", "Bob"))
    engine.run()

    assert not engine.holds(("resp", "Bob"))
    assert engine.ask(("resp", "Bob")) is None


# Backward proof tracing

def test_backward_chaining_proves_goal():
    a = kb.assess(IncidentReport("F1", "fire", casualties=1, trapped=1,
                                 occupied=True, building_type="high_rise"))

    node = a.engine.ask(("priority_candidate", "F1", "Critical"))

    assert node is not None
    assert node.rule_name.startswith("cand_critical")
    assert a.engine.ask(("priority_candidate", "F1", "Low")) is None
    assert a.engine.ask(("need", "F1", "aerial", 1)) is not None
    assert a.engine.ask(("symptom", "F1", "chest_pain")) is None
    assert "life_threat_trapped_in_fire" in a.prove(("life_threat", "F1"))


def test_guards_in_rules():
    rule = Rule("multi", [("casualties", "?i", "?n")],
                [("multi_casualty", "?i")], guards=[("?n", ">=", 3)])

    engine = InferenceEngine([rule])
    engine.assert_facts([("casualties", "A", 2), ("casualties", "B", 5)])
    engine.run()

    assert engine.ask(("multi_casualty", "A")) is None
    assert engine.ask(("multi_casualty", "B")) is not None


# Knowledge graph and ontology

def test_ontology_inheritance_of_capabilities():
    assert DISPATCH_ONTOLOGY.capabilities_of_class("als_ambulance") == {"als", "bls"}
    assert DISPATCH_ONTOLOGY.capabilities_of_class("aerial_ladder") == {"aerial", "fire_suppression"}
    assert "vehicle" in DISPATCH_ONTOLOGY.superclasses("aerial_ladder")


def test_kg_select_bfs_and_transitive_location():
    graph = KnowledgeGraph([
        ("Alice", "enrolledIn", "AI101"),
        ("Bob", "enrolledIn", "AI101"),
        ("Charlie", "enrolledIn", "DS201"),
        ("AI101", "taughtBy", "DrSmith"),
        ("DrSmith", "worksAt", "UniversityX")
    ])

    students = []
    for binding in graph.select([("?s", "enrolledIn", "AI101")]):
        students.append(binding["?s"])

    assert sorted(students) == ["Alice", "Bob"]

    answer = graph.select([("Alice", "enrolledIn", "?c"), ("?c", "taughtBy", "?t")])
    assert answer == [{"?c": "AI101", "?t": "DrSmith"}]

    path = graph.bfs_path("Alice", "UniversityX")
    assert path is not None
    assert [triple[1] for triple in path] == ["enrolledIn", "taughtBy", "worksAt"]

    graph.add("Dublin", "locatedIn", "Ireland")
    graph.add("Ireland", "locatedIn", "Europe")

    assert set(graph.reachable("Dublin", "locatedIn")) == {"Ireland", "Europe"}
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


# Propositional logic

def test_modus_ponens_by_truth_table():
    symbols = ["P", "Q"]
    rules = [(["P"], "Q")]

    assert logic_checks.entails(symbols, ["P"], rules, "Q")
    assert logic_checks.kb_and_not_alpha_unsatisfiable(symbols, ["P"], rules, "Q")
    assert not logic_checks.entails(symbols, ["Q"], rules, "P")


def test_derived_facts_are_entailed():
    a = kb.assess(IncidentReport("M4", "medical", casualties=1, symptoms={"unconscious"}))

    facts = [
        ("life_threat", "M4"),
        ("priority_candidate", "M4", "Critical"),
        ("need", "M4", "als", 1)
    ]

    for fact in facts:
        assert logic_checks.derivation_is_entailed(a.engine, fact) is True


def test_entailment_symbol_limit():
    rule = Rule("r1", [("P",)], [("Q",)])
    engine = InferenceEngine([rule])

    engine.assert_fact(("P",))
    engine.run()

    assert logic_checks.derivation_is_entailed(engine, ("Q",), max_symbols=1) is None
    assert logic_checks.derivation_is_entailed(engine, ("Q",), max_symbols=2) is True
    assert logic_checks.derivation_is_entailed(engine, ("R",)) is False


# Resource integration

def test_requirement_role_ids_and_counts():
    a = kb.assess(IncidentReport("C1", "collision", casualties=3, trapped=1,
                                 hazards={"fuel_leak"}, vehicles_involved=3))

    ids = [requirement.role_id for requirement in a.requirements]

    assert "C1:als#1" in ids
    assert "C1:bls#2" in ids
    assert "C1:rescue_tools#1" in ids
    assert a.capability_counts()["bls"] == 1
    assert len(ids) == len(set(ids))