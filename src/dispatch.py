"""Public dispatch interface"""

from src.csp import solve_csp, solve_greedy

def dispatch(
    assessments,
    responders,
    travel_times,
    algorithm="csp"
):
    """Allocate responders using CSP or greedy allocation
    (Supported algorithms are csp, backtracking and greedy)"""

    # Support both a list and a dictionary of assessments
    if isinstance(assessments, dict):
        assessments = list(assessments.values())
    else:
        assessments = list(assessments)

    if algorithm == "csp":
        result = solve_csp(
            assessments,
            responders,
            travel_times,
            use_mrv=True,
            use_forward_checking=True
        )

    elif algorithm == "backtracking":
        result = solve_csp(
            assessments,
            responders,
            travel_times,
            use_mrv=False,
            use_forward_checking=False
        )

    elif algorithm == "greedy":
        result = solve_greedy(
            assessments,
            responders,
            travel_times
        )

    else:
        raise ValueError(f"Unknown algorithm: {algorithm}")

    assignments = []

    incident_summary = {
        assessment.incident_id: {"required": 0,"assigned": 0}
        for assessment in assessments
    }

    total_travel_time = 0
    weighted_travel_time = 0

    for role_id, responder_id in result["assignment"].items():
        variable = result["variables"][role_id]
        incident_id = variable["incident_id"]
        capability = variable["capability"]
        priority = variable["priority"]
        incident_summary[incident_id]["required"] += 1

        if responder_id is None:
            travel_time = None
            vehicle_class = None
            status = "unassigned"

            explanation = (
                "This resource requirement remains unmet "
                "under the selected allocation."
            )

        else:
            travel_time = travel_times[responder_id][incident_id]
            vehicle_class = responders[responder_id]["vehicle_class"]

            status = "assigned"
            incident_summary[incident_id]["assigned"] += 1
            total_travel_time += travel_time

            weighted_travel_time += (
                variable["priority_rank"] * travel_time
            )
            explanation = (
                f"{responder_id} provides {capability}, "
                f"is available and can reach "
                f"{incident_id} in {travel_time} minutes."
            )

        assignments.append({
            "role_id": role_id,
            "incident_id": incident_id,
            "capability": capability,
            "priority": priority,
            "responder_id": responder_id,
            "vehicle_class": vehicle_class,
            "travel_time": travel_time,
            "status": status,
            "explanation": explanation
        })

    fully_served = 0
    partially_served = 0
    unserved = 0
    no_requirements = 0

    for incident_id, summary in incident_summary.items():
        required = summary["required"]
        assigned = summary["assigned"]

        if required == 0:
            summary["status"] = "no_requirements"
            no_requirements += 1

        elif assigned == required:
            summary["status"] = "fully_served"
            fully_served += 1

        elif assigned > 0:
            summary["status"] = "partially_served"
            partially_served += 1

        else:
            summary["status"] = "unserved"
            unserved += 1

    assigned_count = sum(
        item["responder_id"] is not None
        for item in assignments
    )

    return {
        "algorithm": algorithm,
        "assignments": assignments,
        "incidents": incident_summary,
        "metrics": {
            "total_requirements": len(assignments),
            "assigned_requirements": assigned_count,
            "unassigned_requirements": (len(assignments) - assigned_count),
            "fully_served_incidents": fully_served,
            "partially_served_incidents": partially_served,
            "unserved_incidents": unserved,
            "incidents_without_requirements": no_requirements,
            "total_travel_time": total_travel_time,
            "weighted_travel_time": weighted_travel_time,
            "score": result["score"],
            "nodes_explored": result["nodes_explored"],
            "execution_time": result["execution_time"],
            "optimal": result["optimal"]
        }
    }