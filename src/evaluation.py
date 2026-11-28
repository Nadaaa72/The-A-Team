import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from src.algorithm_comparison import compare_algorithms, calculate_averages
from src.dispatch import dispatch
from src.knowledge_base import EmergencyKnowledgeBase
from src.knowledge_graph import build_dispatch_ontology
from src.ontology import PRIORITY_RANK
from src.travel_matrix import calculate_travel_matrix
from src.simulation import (
    list_scenarios,
    load_scenario,
    create_scenario_graph,
    make_reports,
    responder_locations,
    incident_locations,
    available_responders,
    generate_scenario
)


# Allocation algorithms provided by Lea's dispatch module
DISPATCH_ALGORITHMS = ["csp", "backtracking", "greedy"]


# Folder where the charts and result tables are saved
RESULTS_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets",
    "evaluation"
)


def evaluate_routing(name, iterations=20):
    """
    Compare A* and Dijkstra on every responder-to-incident journey
    in a scenario.
    """

    scenario = load_scenario(name)
    graph = create_scenario_graph(scenario)

    results = compare_algorithms(
        graph,
        responder_locations(scenario["responders"]),
        incident_locations(scenario["incidents"]),
        iterations
    )

    averages = calculate_averages(results)

    rows = []

    for algorithm, values in averages.items():
        rows.append({
            "scenario": name,
            "algorithm": algorithm,
            "average_nodes_explored": round(values["average_nodes_explored"], 2),
            "average_time_ms": round(values["average_execution_time_ms"], 4)
        })

    return rows


def evaluate_road_closure(normal_name="normal", closure_name="road_closure"):
    """
    Compare travel times before and after a road is closed.

    Returns one row for every journey whose travel time changed.
    """

    normal = load_scenario(normal_name)
    closure = load_scenario(closure_name)

    before = calculate_travel_matrix(
        create_scenario_graph(normal),
        responder_locations(normal["responders"]),
        incident_locations(normal["incidents"])
    )

    after = calculate_travel_matrix(
        create_scenario_graph(closure),
        responder_locations(closure["responders"]),
        incident_locations(closure["incidents"])
    )

    rows = []

    for responder_id in before:
        for incident_id in before[responder_id]:
            old_time = before[responder_id][incident_id]
            new_time = after[responder_id][incident_id]

            if old_time != new_time:
                rows.append({
                    "responder": responder_id,
                    "incident": incident_id,
                    "before_minutes": old_time,
                    "after_minutes": new_time,
                    "extra_minutes": new_time - old_time
                })

    return rows


def evaluate_demand(name):
    """
    Compare how many of each capability the incidents need
    with how many available responders can provide it.

    A shortage means the CSP cannot cover every requirement.
    """

    scenario = load_scenario(name)
    knowledge_base = EmergencyKnowledgeBase()
    ontology = build_dispatch_ontology()

    # Capabilities needed by the incidents
    needed = {}

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)

        for capability, count in assessment.capability_counts().items():
            needed[capability] = needed.get(capability, 0) + count

    # Capabilities the available responders can provide
    supply = {}

    for details in available_responders(scenario["responders"]).values():
        for capability in ontology.capabilities_of_class(details["vehicle_class"]):
            supply[capability] = supply.get(capability, 0) + 1

    rows = []

    for capability in sorted(needed):
        rows.append({
            "scenario": name,
            "capability": capability,
            "needed": needed[capability],
            "responders_able": supply.get(capability, 0),
            "shortage": needed[capability] > supply.get(capability, 0)
        })

    # One responder can only fill one role, so also compare the totals
    total_needed = sum(needed.values())
    total_responders = len(available_responders(scenario["responders"]))

    rows.append({
        "scenario": name,
        "capability": "all roles",
        "needed": total_needed,
        "responders_able": total_responders,
        "shortage": total_needed > total_responders
    })

    return rows


def evaluate_priorities(name):
    """
    Return the priority and target response time the knowledge base
    gives each incident in a scenario.
    """

    scenario = load_scenario(name)
    knowledge_base = EmergencyKnowledgeBase()

    rows = []

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)

        rows.append({
            "scenario": name,
            "incident": assessment.incident_id,
            "type": report.incident_type,
            "priority": assessment.priority,
            "target_minutes": assessment.target_response_minutes,
            "roles_needed": len(assessment.requirements)
        })

    # Most urgent incidents first
    rows.sort(key=lambda row: PRIORITY_RANK[row["priority"]], reverse=True)

    return rows


def prepare_dispatch_inputs(scenario):
    """
    Run a scenario through the knowledge base and routing
    to get the inputs Lea's dispatch() needs.
    """

    knowledge_base = EmergencyKnowledgeBase()
    graph = create_scenario_graph(scenario)
    responders = available_responders(scenario["responders"])

    assessments = []

    for report in make_reports(scenario["incidents"]):
        assessments.append(knowledge_base.assess(report))

    travel_times = calculate_travel_matrix(
        graph,
        responder_locations(responders),
        incident_locations(scenario["incidents"])
    )

    return assessments, responders, travel_times


def count_double_bookings(result):
    """
    Count responders that were assigned to more than one role.
    This should always be 0.
    """

    seen = set()
    double_booked = 0

    for item in result["assignments"]:
        responder_id = item["responder_id"]

        if responder_id is None:
            continue

        if responder_id in seen:
            double_booked += 1

        seen.add(responder_id)

    return double_booked


def count_roles_within_target(result, assessments):
    """
    Count assigned roles where the responder arrives within
    the incident's target response time.
    """

    targets = {}

    for assessment in assessments:
        targets[assessment.incident_id] = assessment.target_response_minutes

    within_target = 0

    for item in result["assignments"]:
        if item["responder_id"] is None:
            continue

        if item["travel_time"] <= targets[item["incident_id"]]:
            within_target += 1

    return within_target


def dispatch_rows(scenario, label):
    """
    Run CSP, plain backtracking and greedy on one scenario
    and return one row of results per algorithm.
    """

    assessments, responders, travel_times = prepare_dispatch_inputs(scenario)

    rows = []

    for algorithm in DISPATCH_ALGORITHMS:
        result = dispatch(assessments, responders, travel_times, algorithm=algorithm)
        metrics = result["metrics"]

        total = metrics["total_requirements"]
        assigned = metrics["assigned_requirements"]

        if total > 0:
            coverage = round(100 * assigned / total, 1)
        else:
            coverage = 100.0

        rows.append({
            "scenario": label,
            "algorithm": algorithm,
            "roles_assigned": assigned,
            "roles_needed": total,
            "coverage_percent": coverage,
            # The first number in the score is unmet Critical roles
            "critical_roles_unmet": metrics["score"][0],
            "fully_served_incidents": metrics["fully_served_incidents"],
            "roles_within_target": count_roles_within_target(result, assessments),
            "total_travel_time": metrics["total_travel_time"],
            "weighted_travel_time": metrics["weighted_travel_time"],
            "nodes_explored": metrics["nodes_explored"],
            "time_ms": round(metrics["execution_time"] * 1000, 3),
            "double_bookings": count_double_bookings(result),
            "score": metrics["score"]
        })

    return rows


def evaluate_dispatch(name):
    """
    Compare the allocation algorithms on one saved scenario.
    """

    return dispatch_rows(load_scenario(name), name)


def evaluate_random_dispatch(num_seeds=40, num_incidents=5, num_responders=5):
    """
    Compare CSP and greedy on many random scenarios.

    Scores are compared the same way as in Lea's CSP:
    fewer unmet high-priority roles first, then lower weighted travel time.
    """

    rows = []

    for seed in range(num_seeds):
        scenario = generate_scenario(num_incidents, num_responders, seed)
        results = {}

        for row in dispatch_rows(scenario, "seed " + str(seed)):
            results[row["algorithm"]] = row

        csp_score = results["csp"]["score"]
        greedy_score = results["greedy"]["score"]

        if csp_score < greedy_score:
            winner = "csp better"
        elif csp_score > greedy_score:
            winner = "greedy better"
        else:
            winner = "same"

        rows.append({
            "seed": seed,
            "csp_roles_assigned": results["csp"]["roles_assigned"],
            "greedy_roles_assigned": results["greedy"]["roles_assigned"],
            "csp_weighted_time": results["csp"]["weighted_travel_time"],
            "greedy_weighted_time": results["greedy"]["weighted_travel_time"],
            "csp_double_bookings": results["csp"]["double_bookings"],
            "greedy_double_bookings": results["greedy"]["double_bookings"],
            "csp_score": csp_score,
            "greedy_score": greedy_score,
            "winner": winner
        })

    return rows


def plot_dispatch(dispatch_table, path):
    """
    Bar chart of coverage (% of roles filled) for each algorithm per scenario.

    Coverage is used instead of travel time, because an algorithm that
    leaves roles empty would otherwise look better.
    """

    table = dispatch_table.pivot(
        index="scenario",
        columns="algorithm",
        values="coverage_percent"
    )

    axis = table.plot(kind="bar", figsize=(10, 5))
    axis.set_title("Roles covered by each algorithm (higher is better)")
    axis.set_xlabel("")
    axis.set_ylabel("Coverage (%)")
    axis.set_ylim(0, 115)
    axis.tick_params(axis="x", rotation=20)
    axis.legend(loc="upper center", ncol=3)

    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def plot_random_dispatch(random_table, path):
    """
    Bar chart of how often CSP beat greedy on random scenarios.
    """

    counts = random_table["winner"].value_counts()
    counts = counts.reindex(["csp better", "same", "greedy better"], fill_value=0)

    axis = counts.plot(kind="bar", figsize=(6, 5))
    axis.set_title(f"CSP vs greedy on {len(random_table)} random scenarios")
    axis.set_xlabel("")
    axis.set_ylabel("Number of scenarios")
    axis.tick_params(axis="x", rotation=0)

    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def plot_routing(routing_table, path):
    """
    Bar chart of average nodes explored by A* and Dijkstra per scenario.
    """

    table = routing_table.pivot(
        index="scenario",
        columns="algorithm",
        values="average_nodes_explored"
    )

    axis = table.plot(kind="bar", figsize=(8, 5))
    axis.set_title("Average nodes explored: A* vs Dijkstra")
    axis.set_xlabel("Scenario")
    axis.set_ylabel("Average nodes explored")
    axis.tick_params(axis="x", rotation=0)
    axis.legend(loc="lower right")

    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def plot_demand(demand_table, path):
    """
    Bar charts of capabilities needed vs responders able to provide them,
    with one small chart per scenario.
    """

    scenarios = list(demand_table["scenario"].unique())
    columns = 3
    rows = (len(scenarios) + columns - 1) // columns

    figure, axes = plt.subplots(rows, columns, figsize=(14, 4 * rows))
    axes = axes.flatten()

    for axis, name in zip(axes, scenarios):
        table = demand_table[demand_table["scenario"] == name]

        table.plot(
            x="capability",
            y=["needed", "responders_able"],
            kind="bar",
            ax=axis,
            legend=False
        )
        axis.set_title(name)
        axis.set_xlabel("")
        axis.set_ylabel("Count")
        axis.tick_params(axis="x", rotation=30, labelsize=8)

    # Hide any empty charts in the grid
    for axis in axes[len(scenarios):]:
        axis.set_visible(False)

    axes[0].legend(["needed", "responders able"])
    figure.suptitle("Capabilities needed vs responders able to provide them")

    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def evaluate_assignments(name):
    """
    Return every role and which responder each algorithm gave it,
    including roles that were left unmet.
    """

    assessments, responders, travel_times = prepare_dispatch_inputs(load_scenario(name))

    rows = []

    for algorithm in DISPATCH_ALGORITHMS:
        result = dispatch(assessments, responders, travel_times, algorithm=algorithm)

        for item in result["assignments"]:
            rows.append({
                "scenario": name,
                "algorithm": algorithm,
                "role_id": item["role_id"],
                "priority": item["priority"],
                "capability": item["capability"],
                "responder_id": item["responder_id"],
                "travel_time": item["travel_time"],
                "status": item["status"]
            })

    return rows


def inference_trace(name):
    """
    Return the knowledge base reasoning for every incident in a scenario:
    the forward chaining rounds, the rules fired and the explanation.
    """

    scenario = load_scenario(name)
    knowledge_base = EmergencyKnowledgeBase()

    lines = [f"Inference trace for scenario: {name}", ""]

    for report in make_reports(scenario["incidents"]):
        assessment = knowledge_base.assess(report)
        details = assessment.to_dict()

        lines.append("=" * 60)
        lines.append(details["explanation"])
        lines.append("")
        lines.append(f"Rules fired ({len(details['rules_fired'])}):")

        for rule in details["rules_fired"]:
            lines.append(f"  {rule}")

        lines.append("")
        lines.append("Forward chaining rounds:")

        for number, round_facts in enumerate(details["forward_chaining_rounds"], start=1):
            lines.append(f"  Round {number}: {', '.join(round_facts)}")

        lines.append("")

    return "\n".join(lines)


def run_evaluation():
    """
    Run every evaluation, print the results and save tables and charts.
    """

    os.makedirs(RESULTS_FOLDER, exist_ok=True)

    routing_rows = []
    demand_rows = []
    priority_rows = []
    dispatch_table_rows = []
    assignment_rows = []

    for name in list_scenarios():
        routing_rows += evaluate_routing(name)
        demand_rows += evaluate_demand(name)
        priority_rows += evaluate_priorities(name)
        dispatch_table_rows += evaluate_dispatch(name)
        assignment_rows += evaluate_assignments(name)

    tables = {
        "routing": pd.DataFrame(routing_rows),
        "road_closure": pd.DataFrame(evaluate_road_closure()),
        "demand": pd.DataFrame(demand_rows),
        "priorities": pd.DataFrame(priority_rows),
        "dispatch": pd.DataFrame(dispatch_table_rows),
        "assignments": pd.DataFrame(assignment_rows),
        "random_dispatch": pd.DataFrame(evaluate_random_dispatch())
    }

    for table_name, table in tables.items():
        print(f"\n=== {table_name} ===")
        print(table.to_string(index=False))

        table.to_csv(os.path.join(RESULTS_FOLDER, table_name + ".csv"), index=False)

    plot_routing(tables["routing"], os.path.join(RESULTS_FOLDER, "routing.png"))
    plot_demand(tables["demand"], os.path.join(RESULTS_FOLDER, "demand.png"))
    plot_dispatch(tables["dispatch"], os.path.join(RESULTS_FOLDER, "dispatch.png"))
    plot_random_dispatch(tables["random_dispatch"], os.path.join(RESULTS_FOLDER, "random_dispatch.png"))

    trace_path = os.path.join(RESULTS_FOLDER, "knowledge_intensive_trace.txt")

    with open(trace_path, "w", encoding="utf-8") as file:
        file.write(inference_trace("knowledge_intensive"))

    winners = tables["random_dispatch"]["winner"].value_counts()
    print("\nCSP vs greedy on random scenarios:")
    print(winners.to_string())

    print(f"\nResults saved to {RESULTS_FOLDER}")

    return tables


if __name__ == "__main__":
    run_evaluation()
