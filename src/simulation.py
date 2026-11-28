import copy
import json
import os

from src.knowledge_base import IncidentReport
from src.knowledge_graph import build_dispatch_ontology
from src.sample_network import create_sample_network


# Folder where the scenario JSON files are stored
SCENARIO_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "scenarios"
)


def list_scenarios():
    """
    Return the names of all scenarios in the data/scenarios folder.
    """

    names = []

    for file_name in sorted(os.listdir(SCENARIO_FOLDER)):
        if file_name.endswith(".json"):
            names.append(file_name[:-5])

    return names


def load_scenario(name):
    """
    Load a scenario from data/scenarios/<name>.json.

    A scenario contains responders, incidents and any closed roads.
    """

    path = os.path.join(SCENARIO_FOLDER, name + ".json")

    if not os.path.exists(path):
        raise ValueError(f"Unknown scenario: {name}")

    with open(path, encoding="utf-8") as file:
        scenario = json.load(file)

    # Closed roads are optional
    if "closed_roads" not in scenario:
        scenario["closed_roads"] = []

    return scenario


def create_responders(name="normal"):
    """
    Return the responders for a scenario.

    Each responder has a location, a vehicle class and availability.
    """

    return load_scenario(name)["responders"]


def create_incidents(name="normal"):
    """
    Return the incidents for a scenario.

    Each incident has a location and a report for the knowledge base.
    """

    return load_scenario(name)["incidents"]


def available_responders(responders):
    """
    Return only the responders that are currently available.
    """

    result = {}

    for responder_id, details in responders.items():
        if details["available"]:
            result[responder_id] = details

    return result


def responder_locations(responders):
    """
    Return a dictionary mapping responder IDs to graph locations.

    This is the format calculate_travel_matrix() expects.
    """

    locations = {}

    for responder_id, details in responders.items():
        locations[responder_id] = details["location"]

    return locations


def incident_locations(incidents):
    """
    Return a dictionary mapping incident IDs to graph locations.

    This is the format calculate_travel_matrix() expects.
    """

    locations = {}

    for incident_id, details in incidents.items():
        locations[incident_id] = details["location"]

    return locations


def make_reports(incidents):
    """
    Turn each incident into an IncidentReport for the knowledge base.
    """

    reports = []

    for incident_id, details in incidents.items():
        report = IncidentReport(incident_id, **details["report"])
        reports.append(report)

    return reports


def close_road(graph, start, end):
    """
    Return a copy of the graph with the road between two locations removed.

    The original graph is not changed.
    """

    if start not in graph.adjacency or end not in graph.adjacency:
        raise ValueError(f"Unknown road: {start} to {end}")

    if end not in graph.adjacency[start]:
        raise ValueError(f"No road between {start} and {end}")

    new_graph = copy.deepcopy(graph)

    # Roads are bidirectional, so remove both directions
    del new_graph.adjacency[start][end]

    if start in new_graph.adjacency[end]:
        del new_graph.adjacency[end][start]

    return new_graph


def create_scenario_graph(scenario):
    """
    Build the road network for a scenario, with any closed roads removed.
    """

    graph = create_sample_network()

    for start, end in scenario["closed_roads"]:
        graph = close_road(graph, start, end)

    return graph


def check_scenario(scenario, graph):
    """
    Check that a scenario is valid before it is used.

    Returns a list of problems. An empty list means the scenario is valid.
    """

    problems = []
    locations = graph.get_locations()
    ontology = build_dispatch_ontology()

    for responder_id, details in scenario["responders"].items():
        if details["location"] not in locations:
            problems.append(f"{responder_id} has unknown location {details['location']}")

        # A valid vehicle class provides at least one capability
        if not ontology.capabilities_of_class(details["vehicle_class"]):
            problems.append(f"{responder_id} has unknown vehicle class {details['vehicle_class']}")

    for incident_id, details in scenario["incidents"].items():
        if details["location"] not in locations:
            problems.append(f"{incident_id} has unknown location {details['location']}")

        try:
            IncidentReport(incident_id, **details["report"])
        except (ValueError, TypeError) as error:
            problems.append(f"{incident_id} has an invalid report: {error}")

    return problems
