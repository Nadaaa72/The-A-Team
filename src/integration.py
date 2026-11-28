
from src.simulation import (
    load_scenario,
    create_scenario_graph,
    check_scenario,
    make_reports,
    responder_locations,
    incident_locations,
    list_scenarios
)

from src.knowledge_base import EmergencyKnowledgeBase
from src.travel_matrix import calculate_travel_matrix
from src.dispatch import dispatch


def run_pipeline(
    scenario_name="normal",
    routing_algorithm="astar",
    dispatch_algorithm="csp"
):
    """
    Integrate simulation, knowledge reasoning,
    pathfinding and intelligent dispatch.
    """

    # Load simulation scenario
    scenario = load_scenario(scenario_name)

    responders = scenario["responders"]
    incidents = scenario["incidents"]

    # Create and validate the road network
    graph = create_scenario_graph(scenario)

    problems = check_scenario(scenario, graph)

    if problems:
        raise ValueError("; ".join(problems))

    # Assess incidents using the knowledge base
    reports = make_reports(incidents)

    knowledge_base = EmergencyKnowledgeBase()
    assessments = knowledge_base.assess_all(reports)

    # Calculate travel times
    travel_times = calculate_travel_matrix(
        graph,
        responder_locations(responders),
        incident_locations(incidents),
        algorithm=routing_algorithm
    )

    # Allocate responders using the selected dispatch algorithm
    dispatch_result = dispatch(
        assessments,
        responders,
        travel_times,
        algorithm=dispatch_algorithm
    )

    # Combine results
    return {
        "scenario_name": scenario_name,
        "routing_algorithm": routing_algorithm,
        "dispatch_algorithm": dispatch_algorithm,
        "graph": graph,
        "responders": responders,
        "incidents": incidents,
        "assessments": assessments,
        "travel_times": travel_times,
        "dispatch": dispatch_result
    }


if __name__ == "__main__":

    # Automatically discover all available scenarios
    scenarios = list_scenarios()

    for scenario in scenarios:

        print(f"\n{'=' * 50}")
        print(f"SCENARIO: {scenario.upper()}")
        print("=" * 50)

        results = run_pipeline(scenario)

        metrics = results["dispatch"]["metrics"]

        print("Total requirements:",
              metrics["total_requirements"])

        print("Assigned requirements:",
              metrics["assigned_requirements"])

        print("Unassigned requirements:",
              metrics["unassigned_requirements"])

        print("Total travel time:",
              metrics["total_travel_time"])

        print("Nodes explored:",
              metrics["nodes_explored"])

        print("Optimal:",
              metrics["optimal"])

        print("\nASSIGNMENTS")

        for assignment in results["dispatch"]["assignments"]:
            print(
                assignment["incident_id"],
                "|", assignment["capability"],
                "|", assignment["responder_id"],
                "|", assignment["status"]
            )
