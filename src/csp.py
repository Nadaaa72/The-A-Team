"""Constraint satisfaction problem (CSP) for emergency dispatch"""

from math import isfinite
from time import perf_counter
from src.ontology import PRIORITY_RANK
from src.knowledge_graph import DISPATCH_ONTOLOGY

# CSP variables
def build_variables(assessments):
    """Convert inferred resource requirements into CSP variables"""
    variables = {}
    for assessment in assessments:

        for requirement in assessment.requirements:

            role_id = requirement.role_id

            variables[role_id] = {
                "incident_id": assessment.incident_id,
                "capability": requirement.capability,
                "slot": requirement.slot,
                "priority": assessment.priority,
                "priority_rank": PRIORITY_RANK[assessment.priority]
            }
    return variables

# CSP domains
def build_domains(variables, responders, travel_times):
    """Find eligible responders for every required resource"""
    domains = {}
    for role_id, variable in variables.items():

        incident_id = variable["incident_id"]
        capability = variable["capability"]
        eligible = []

        for responder_id, responder in responders.items():
            if not responder["available"]:
                continue
            vehicle_class = responder["vehicle_class"]
            capabilities = (
                DISPATCH_ONTOLOGY.capabilities_of_class(
                    vehicle_class
                )
            )

            if capability not in capabilities:
                continue
            travel_time = travel_times[responder_id][incident_id]
            if not isfinite(travel_time):
                continue
            if travel_time < 0:
                raise ValueError("Negative travel time")
            eligible.append(responder_id)

        # Try closer responders first
        eligible.sort(
            key=lambda responder_id: (
                travel_times[responder_id][incident_id],
                responder_id
            )
        )
        # None represents an unmet resource requirement
        domains[role_id] = eligible + [None]
    return domains

# Constraint check
def is_consistent(responder_id, assignment):
    """Prevent the same responder from being assigned twice"""
    if responder_id is None:
        return True
    return responder_id not in assignment.values()

# Minimum remaining values (MRV)
def select_variable(variables, domains, assignment, use_mrv):
    """Select the next unassigned CSP variable"""
    unassigned = [
        role_id
        for role_id in variables
        if role_id not in assignment
    ]
    if not use_mrv:
        return unassigned[0]

    return min(
        unassigned,
        key=lambda role_id: (
            sum(
                responder_id is not None
                and is_consistent(responder_id, assignment)
                for responder_id in domains[role_id]
            ),
            -variables[role_id]["priority_rank"],
            role_id
        )
    )

# Forward checking
def forward_check(domains, assignment, responder_id):
    """Remove an assigned responder from remaining domains"""
    updated_domains = {
        role_id: list(domain)
        for role_id, domain in domains.items()
    }

    if responder_id is None:
        return updated_domains
    for role_id, domain in updated_domains.items():
        if role_id in assignment:
            continue
        if responder_id in domain:
            domain.remove(responder_id)
    return updated_domains

# Optimisation objective
def calculate_score(assignment, variables, travel_times):
    """Minimise unmet requirements by priority first,then 
    by priority-weighted travel time (lower scores are better)"""
    unmet = {
        rank: 0
        for rank in PRIORITY_RANK.values()
}

    weighted_time = 0

    for role_id, responder_id in assignment.items():
        variable = variables[role_id]
        rank = variable["priority_rank"]
        incident_id = variable["incident_id"]
        if responder_id is None:
            unmet[rank] += 1
        else:
            travel_time = travel_times[responder_id][incident_id]
            weighted_time += rank * travel_time

    priority_order = sorted(unmet, reverse=True)

    return tuple(
        unmet[rank] for rank in priority_order) + (weighted_time,)

# Backtracking search
def solve_csp(
    assessments,
    responders,
    travel_times,
    use_mrv=True,
    use_forward_checking=True):
    """Find the best feasible emergency dispatch allocation"""
    start_time = perf_counter()
    variables = build_variables(assessments)
    domains = build_domains(
        variables,
        responders,
        travel_times)

    best_assignment = None
    best_score = None

    nodes_explored = 0

    def backtrack(assignment, current_domains):
        nonlocal best_assignment
        nonlocal best_score
        nonlocal nodes_explored

        nodes_explored += 1

        # All variables have been assigned
        if len(assignment) == len(variables):
            score = calculate_score(
                assignment,
                variables,
                travel_times
            )

            if best_score is None or score < best_score:
                best_score = score
                best_assignment = assignment.copy()
            return

        role_id = select_variable(
            variables,
            current_domains,
            assignment,
            use_mrv
        )

        for responder_id in current_domains[role_id]:
            if not is_consistent(responder_id, assignment):
                continue

            assignment[role_id] = responder_id

            if use_forward_checking:
                next_domains = forward_check(
                    current_domains,
                    assignment,
                    responder_id
                )
            else:
                next_domains = current_domains

            backtrack(assignment, next_domains)

            # Undo the assignment before trying another
            del assignment[role_id]

    backtrack({}, domains)

    return {
        "assignment": best_assignment,
        "variables": variables,
        "score": best_score,
        "nodes_explored": nodes_explored,
        "execution_time": perf_counter() - start_time,
        "optimal": True
    }

# Greedy baseline
def solve_greedy(assessments, responders, travel_times):
    """Allocate the nearest eligible responder by priority"""
    start_time = perf_counter()
    variables = build_variables(assessments)

    domains = build_domains(
        variables,
        responders,
        travel_times
    )

    assignment = {}

    ordered_variables = sorted(
        variables,
        key=lambda role_id: (
            -variables[role_id]["priority_rank"],
            role_id
        )
    )

    for role_id in ordered_variables:
        for responder_id in domains[role_id]:
            if is_consistent(responder_id, assignment):
                assignment[role_id] = responder_id
                break

    return {
        "assignment": assignment,
        "variables": variables,
        "score": calculate_score(
            assignment,
            variables,
            travel_times
        ),
        "nodes_explored": None,
        "execution_time": perf_counter() - start_time,
        "optimal": None
    }