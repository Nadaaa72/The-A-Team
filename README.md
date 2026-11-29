# Emergency Response AI Command Centre

**Dublin Emergency Response AI System: Knowledge-Driven Dispatch and Routing**

AINL3001 · Knowledge-Driven Artificial Intelligence · TU Dublin · The A-Team · 2026–2027

A Python-based educational simulation that combines symbolic reasoning, informed search and constraint optimisation to allocate limited emergency responders across competing incidents in a simulated Dublin road network.

[Project proposal](proposal/proposal.md) · [Technical report](docs/report.md)

## Overview

Emergency dispatch involves more than finding the nearest vehicle. Responders must have suitable capabilities, be available, have a reachable route and be allocated without preventing other urgent incidents from receiving essential resources.

Our system addresses this problem through three connected AI decisions:

| Decision | AI technique | Output |
| --- | --- | --- |
| What resources are needed? | Ontology, symbolic facts and forward chaining | Incident priority, required capabilities and inference explanations |
| How can responders reach incidents? | A* and Dijkstra's algorithm | Shortest estimated travel times and routes |
| Which responders should be allocated? | Constraint optimisation | Feasible, priority-aware assignments and unmet requirements |

The minimum viable product is an integrated dispatch simulation with explainable decisions, predefined scenarios, reproducible experiments and automated tests. The dashboard is intended to expose these decisions through a user-facing interface, rather than act as a separate AI technique.

> **Scope:** The road network, travel times, incident rules and response targets are educational models. This system does not use live traffic or patient data and must not be used for operational emergency dispatch.

## Quick start

Run the following commands from a terminal. Python 3 is required; the project dependencies are listed in `requirements.txt`.

```bash
git clone https://github.com/Nadaaa72/The-A-Team.git
cd The-A-Team
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1` instead of the corresponding virtual-environment commands above.
### Run the interactive dashboard

From the repository root, with the virtual environment active and all dependencies installed, run:

```bash
python -m streamlit run app.py
```

The dashboard should open automatically in your web browser. Alternatively, visit http://localhost:8501.

#### Using the dashboard

1. Select one of the six predefined emergency scenarios.
2. Choose A* or Dijkstra as the routing algorithm.
3. Choose CSP, basic backtracking or greedy as the dispatch algorithm.
4. Click **Run Simulation**.
5. Explore the results through the following tabs:

| Tab | Functionality |
| --- | --- |
| Dispatch | Resource assignments, unmet requirements and response-target indicators |
| Reasoning | Incident priorities, inferred requirements, rules fired and forward-chaining traces |
| Routing | Travel-time matrix, interactive Folium map, selected routes and road closures |
| Comparison | Compare allocation coverage, optimisation scores, travel times and search effort |

![Interactive routing dashboard](assets/dashboard/normal_routing.png)

The dashboard uses a simulated Dublin road network. An internet connection is required to display the OpenStreetMap background, but the underlying AI algorithms operate locally.

To stop the dashboard, press `Ctrl+C` in the terminal.
### Run the integrated AI pipeline

Run all four predefined scenarios through the integrated pipeline from the repository root with the virtual environment active:

```bash
python -m src.integration
```

This prints the allocation results and metrics for each scenario. To inspect the individual components and their outputs in more detail, follow the Python example below.

From the repository root with the virtual environment active, start Python:

```bash
python
```

Paste the following into the Python interpreter. This example does not require the dashboard, external APIs or credentials.

```python
from src.simulation import load_scenario, make_reports, create_scenario_graph
from src.simulation import responder_locations, incident_locations
from src.knowledge_base import EmergencyKnowledgeBase
from src.travel_matrix import calculate_travel_matrix
from src.dispatch import dispatch

scenario = load_scenario("normal")
responders = scenario["responders"]
incidents = scenario["incidents"]
graph = create_scenario_graph(scenario)

kb = EmergencyKnowledgeBase()
assessments = [kb.assess(report) for report in make_reports(incidents)]
travel_times = calculate_travel_matrix(
    graph, responder_locations(responders), incident_locations(incidents)
)
result = dispatch(assessments, responders, travel_times, algorithm="csp")

print(*[item["explanation"] for item in result["assignments"]], sep="\n")
print(result["metrics"])
```

To inspect the reasoning behind an incident assessment, run:

```python
print(next(a for a in assessments if a.incident_id == "Incident 2").explain())
```

To compare allocation algorithms on the same inputs:

```python
print(*[(name, dispatch(assessments, responders, travel_times, algorithm=name)["metrics"]["score"]) for name in ("csp", "backtracking", "greedy")], sep="\n")
```

Use `exit()` to leave the interpreter.

### Example output

The following is a normal-scenario result from an earlier local integration run, presented as a table rather than a verbatim console transcript.

| Incident | Required capability | Allocated responder | Estimated travel time |
| --- | --- | --- | ---: |
| Incident 1 | Fire suppression | Fire Engine 1 | 5 min |
| Incident 1 | Basic life support | Ambulance 3 | 7 min |
| Incident 2 | Advanced life support | Ambulance 1 | 5 min |
| Incident 3 | Basic life support | Ambulance 2 | 7 min |

All four resource requirements were fulfilled, all three incidents were fully served, and total estimated travel time was 24 minutes. The lexicographic score was `(0, 0, 0, 0, 58)`.

In this scenario, Incident 2 reports a simulated cardiac arrest. The rule base derives a life-threatening condition, Critical priority and a need for advanced medical care. The ontology identifies ALS-capable vehicles, the routing component supplies travel costs, and the CSP solver assigns an eligible responder while considering the requirements of the other incidents.

## System architecture

```mermaid
flowchart TD
    S[Simulation and scenario data] --> F[Incident reports and facts]
    S --> G[Weighted road graph]
    S --> V[Responder availability and classes]
    K[(Rules and domain ontology)] --> R[Forward-chaining inference]
    F --> R
    R --> P[Priorities and resource requirements]
    G --> A[A* or Dijkstra]
    V --> A
    F --> A
    A --> T[Travel time matrix]
    K --> C[Constraint optimisation]
    P --> C
    T --> C
    V --> C
    C --> O[Assignments, explanations and metrics]
    R --> E[Reasoning traces]
    O --> Q[Evaluation and output]
    E --> Q
```

Each AI component has a separate responsibility. The reasoning engine determines the required capabilities rather than choosing specific vehicles. The pathfinding component calculates travel costs rather than selecting allocations. Dispatch combines both outputs with responder availability and ontology-based eligibility.

| Component | Source files |
| --- | --- |
| Incident simulation and scenario generation | [`simulation.py`](src/simulation.py) |
| Ontology and knowledge graph | [`ontology.py`](src/ontology.py), [`knowledge_graph.py`](src/knowledge_graph.py) |
| Rule-based reasoning | [`knowledge_base.py`](src/knowledge_base.py), [`rules.py`](src/rules.py), [`inference_engine.py`](src/inference_engine.py) |
| Road network and route search | [`graph.py`](src/graph.py), [`sample_network.py`](src/sample_network.py), [`pathfinding.py`](src/pathfinding.py) |
| Responder-to-incident costs | [`travel_matrix.py`](src/travel_matrix.py) |
| Constraint optimisation and dispatch | [`csp.py`](src/csp.py), [`dispatch.py`](src/dispatch.py) |
| Experimental evaluation | [`evaluation.py`](src/evaluation.py), [`algorithm_comparison.py`](src/algorithm_comparison.py) |

## AIMA-inspired problem formulation

The project separates domain-specific problem definitions from general AI problem-solving methods, following the AIMA framework used in the module.

| Element | Knowledge reasoning | Pathfinding | Dispatch optimisation |
| --- | --- | --- | --- |
| Problem | Infer priority and resource needs | Find a minimum-cost route | Allocate limited responders |
| Initial state | Facts from an incident report | Responder's starting node | Empty assignment |
| State | Known and inferred facts | Current graph node | Partial mapping of resource roles to responders or `None` |
| Actions | Fire an applicable rule | Traverse a connected road | Assign an eligible unused responder or `None` |
| Transition | Add derived facts | Move to a neighbouring node | Extend assignment; optionally reduce remaining domains |
| Goal | Derive a priority and resource requirements through the inference phases | Reach the incident location | Consider every resource role and satisfy all hard constraints |
| Objective | Justified conclusions | Minimise summed edge weights | Minimise unmet requirements by priority, then weighted travel time |
| Method | Forward chaining and conflict resolution | A* and Dijkstra | Backtracking, MRV and forward checking |

Knowledge is represented explicitly as facts, rules, ontology triples, a weighted graph and CSP variables/domains. The reasoning mechanisms operate on these representations rather than learning from labelled training data.

## AI techniques

### 1. Knowledge representation and reasoning

Incident reports are converted into symbolic facts describing incident type, casualties, symptoms, hazards, entrapment and building characteristics. Forward chaining derives intermediate facts, candidate priorities and resource requirements. The highest-ranked candidate priority is selected when multiple priorities are inferred; a second inference phase derives priority-dependent requirements.

The ontology represents classes and relationships as subject–predicate–object triples. Capability inheritance allows, for example, an ALS ambulance to satisfy a BLS requirement. An aerial ladder also inherits fire-suppression capability from its parent class. The knowledge base records rule firings and explanations for derived conclusions.

The educational priority model is:

| Priority | Rank | Simulated response target |
| --- | ---: | ---: |
| Critical | 4 | 8 min |
| High | 3 | 15 min |
| Medium | 2 | 30 min |
| Low | 1 | 60 min |

Response targets are used for evaluation, not enforced as hard dispatch constraints.

### 2. Pathfinding and search

The simulated Dublin network has seven locations and ten bidirectional roads before scenario-specific closures. Nodes represent locations; edge weights represent estimated travel times in minutes.

Dijkstra provides the shortest-path baseline for non-negative edge weights. A* uses `f(n) = g(n) + h(n)`, where `g(n)` is accumulated travel cost and `h(n)` estimates remaining travel time using geographical distance and an assumed maximum speed. Optimality of the heuristic-based search depends on the relevant heuristic assumptions; the benchmark compares actual route costs with Dijkstra.

The travel matrix uses `travel_times[responder_id][incident_id]`. An infinite travel time represents an unreachable destination.

### 3. Constraint satisfaction and optimisation

Every inferred resource requirement is a variable, including distinct slots when an incident needs several responders. Domains contain compatible, available and reachable vehicles, plus `None` for an unmet role.

Hard constraints prevent incompatible assignments, unavailable or unreachable vehicles, and double-booking. Basic backtracking searches feasible assignments; MRV selects the variable with the fewest currently eligible real responders, breaking ties by priority and role identifier. Forward checking removes a chosen responder from remaining domains. Nearest eligible responders are tried first, with `None` last.

The solver compares complete decisions using the following lexicographic objective:

```text
minimise (unmet Critical, unmet High, unmet Medium, unmet Low,
          sum of priority rank × assigned travel time)
```

This means reducing an unmet higher-priority role takes precedence over reducing lower-priority unmet roles or travel time. The exhaustive solver finds an optimum under this objective when it completes. Greedy allocation processes roles by priority and chooses the nearest eligible unused responder without revisiting earlier decisions.

**Why use CSP on a small problem?** Competing requirements can make locally attractive choices globally poor. A controlled test uses two same-priority BLS requirements, with the following travel times:

| Responder | Incident 1 | Incident 2 |
| --- | ---: | ---: |
| Ambulance 1 | 2 min | 3 min |
| Ambulance 2 | 4 min | Unreachable |

Greedy assigns Ambulance 1 to Incident 1 and leaves Incident 2 unserved. CSP can assign Ambulance 2 to Incident 1 and Ambulance 1 to Incident 2, fulfilling both requirements. This illustrates the value of reasoning over shared resources, even with a small fleet. See [`tests/test_csp.py`](tests/test_csp.py).

## Simulation scenarios

Scenarios are stored as JSON in [`data/scenarios/`](data/scenarios/).

| Scenario | Purpose |
| --- | --- |
| `normal` | Verify allocation when sufficient resources are available |
| `shortage` | Examine prioritisation when available responders are insufficient |
| `specialist` | Examine competing specialist and multi-resource requirements |
| `road_closure` | Recalculate routing and allocations with a road removed |
| `competing_resources` | Show greedy sending the only aerial ladder to the closer fire, while CSP keeps it for the high-rise that needs it |
| `knowledge_intensive` | Show many interacting rules (18 and 17 fired) setting Critical priority and specialist requirements |

The quick-start example can be run with any of these scenario names. Additional scenarios can be generated with `generate_scenario(num_incidents=5, num_responders=5, seed=1)` from `src.simulation`. The same seed and parameters reproduce the same generated input. Road closures are modelled by removing edges from a scenario graph; this is not continuous real-time replanning.

## Evaluation and testing

### Reproduce the experiments

```bash
python -m src.evaluation
```

The evaluation module compares A* and Dijkstra across the predefined scenarios, analyses road closure impact and capability demand, and compares CSP, basic backtracking and greedy. It also runs a default set of 40 seeded random scenarios with five incidents and five responders per scenario.

The command writes results to `assets/evaluation/`, including:

| Output | Contents |
| --- | --- |
| `routing.csv`, `routing.png` | A* vs Dijkstra search effort and timing |
| `road_closure.csv` | Changed responder-to-incident travel times |
| `demand.csv`, `demand.png` | Required and available capabilities |
| `priorities.csv` | Inferred priorities, response targets and role counts |
| `dispatch.csv`, `dispatch.png` | Dispatch comparison across saved scenarios (chart shows coverage per algorithm) |
| `assignments.csv` | Every role and the responder each algorithm gave it, including unmet roles |
| `random_dispatch.csv`, `random_dispatch.png` | CSP vs greedy across generated scenarios |
| `knowledge_intensive_trace.txt` | Full inference trace for the knowledge-intensive scenario: rules fired, forward chaining rounds and explanations |

The evaluation records allocation coverage, unmet Critical roles, fully served incidents, roles within response targets, weighted travel time, nodes explored, execution time, double-bookings and objective scores. Compare allocation quality using the full lexicographic score: a shorter total travel time alone does not establish a better allocation if more roles are unfulfilled.

### Results

Routing figures are from the benchmark in Section 5.6 of the report. Dispatch figures are from `python -m src.evaluation` on the final code.

| Routing metric (sample network, 12 journeys) | A* | Dijkstra |
| --- | ---: | ---: |
| Average execution time | 0.01125 ms | 0.00467 ms |
| Average nodes explored | 3.42 | 3.92 |

Both algorithms returned identical shortest travel times in this benchmark. A* explored fewer nodes, but Dijkstra ran faster on the small network. This demonstrates that fewer node expansions do not necessarily imply lower runtime.

| Scenario | CSP roles fulfilled | Greedy roles fulfilled | CSP nodes | Basic backtracking nodes |
| --- | ---: | ---: | ---: | ---: |
| Normal | 4/4 | 4/4 | 61 | 67 |
| Shortage | 3/5 | 3/5 | 103 | 109 |
| Specialist | 4/6 | 4/6 | 143 | 149 |
| Road closure | 4/4 | 4/4 | 61 | 67 |
| Competing resources | 3/3 | 2/3 | 30 | 32 |
| Knowledge-intensive | 10/10 | 9/10 | 103,023 | 113,844 |

CSP and basic backtracking achieved the same objective score in every scenario. Greedy matched them on the first four, but fell short on competing resources and knowledge-intensive, where it sent the aerial ladder to the closest fire and left the high-rise without one (leaving a Critical role unmet in the knowledge-intensive scenario). The heuristics reduced search nodes, but do not guarantee faster execution because of their computational overhead.

![Roles covered by each algorithm](assets/evaluation/dispatch.png)

| CSP vs greedy on 40 seeded random scenarios (full score) | Scenarios |
| --- | ---: |
| CSP better | 19 |
| Tied | 21 |
| Greedy better | 0 |

![CSP vs greedy on 40 random scenarios](assets/evaluation/random_dispatch.png)

See Section 9.7 of the [report](docs/report.md) for the full discussion.

### Automated tests

```bash
python -m pytest -q
```

The test suite includes route search, travel matrices, scenario generation, allocation constraints, capability inheritance, greedy counterexamples, priority handling and evaluation. On the final run all 161 tests passed (see Section 9.9 of the report for the breakdown by file).

## Dependencies and repository structure

| Package | Purpose |
| --- | --- |
| `streamlit` | Interactive dashboard framework |
| `pandas` | Dashboard tables, evaluation tables and CSV exports |
| `matplotlib` | Evaluation charts |
| `pytest` | Automated testing |
| `folium` | Interactive geographical maps and route visualisation |
| `streamlit-folium` | Integration of Folium maps into Streamlit |

The core AI algorithms use Python's standard library.

```text
The-A-Team/
├── README.md
├── app.py             # Interactive Streamlitdashboard
├── requirements.txt
├── proposal/          # Original proposal and design diagrams
├── docs/              # Technical report
├── src/               # AI algorithms, simulation and evaluation
├── data/scenarios/    # Predefined JSON scenarios
├── tests/             # Automated tests
├── assets/            # Diagrams, screenshots and generated results
└── presentation/      # Group presentation materials
```



## Limitations

- The rules, response targets and road network are simplified educational models and are not validated emergency protocols.
- The solver considers a static allocation snapshot; it does not model continuous vehicle movement, service duration or ongoing reassignment.
- Exhaustive CSP search has exponential worst-case complexity. MRV and forward checking improve search ordering and domain filtering but do not eliminate this limitation.
- The optimisation prioritises fulfilled resource roles rather than directly maximising the number of fully served incidents or enforcing response deadlines.
- Performance results on the small synthetic network do not establish effectiveness at real city scale.

## Team contributions

| Contributor | GitHub | Primary technical contribution |
| --- | --- | --- |
| Lea Stanisavljevic | [@bytelea](https://github.com/bytelea) | CSP modelling, backtracking, MRV, forward checking, greedy baseline, dispatch interface and allocation tests |
| Richard Taiwo | [@richytaiwo](https://github.com/richytaiwo) | Ontology, knowledge graph, facts, inference rules, conflict resolution and reasoning explanations |
| Monike Ozeias Santos | [@monikeoz](https://github.com/monikeoz) | Weighted road graph, A*, Dijkstra, travel matrix, routing benchmarks and tests |
| Nada Abassi | [@Nadaaa72](https://github.com/Nadaaa72) | Scenario simulation, seeded generation, evaluation code, metrics and charts |
| Hania Amear | [@HaniaAmear25](https://github.com/HaniaAmear25) | End-to-end system integration, component interfaces, scenario validation, integration regression tests, algorithm comparisons, reasoning explanations, response-target indicators and interactive Streamlit/Folium dashboard |


## References and AI acknowledgement

The project draws on the classical AI concepts taught in AINL3001 and Russell and Norvig's *Artificial Intelligence: A Modern Approach*. See the [technical report](docs/report.md) for the full references and technical discussion.

Generative AI tools were used during proposal preparation, implementation advice assistance and documentation drafting. 

<!-- Before submission, each team member should complete their own accurate AI-use disclosure in the report, including any code or tests drafted with AI assistance. Confirm this acknowledgement with the team. -->
