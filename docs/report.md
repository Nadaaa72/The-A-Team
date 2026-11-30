# Emergency Response AI Command Centre

## Dublin Emergency Response AI System

**Module:** AINL3001 - Knowledge-Driven Artificial Intelligence  
**Programme:** BSc Data Science and Artificial Intelligence (TU850/3)  
**Lecturer:** Dr. Bianca Schoen-Phelan  
**Institution:** Technological University Dublin  
**Academic Year:** 2026-2027  
**Team:** The A-Team

---

## Team Members

| Name | GitHub | Primary Responsibility |
| :--- | :--- | :--- |
| Lea Stanisavljevic | [@bytelea](https://github.com/bytelea) | CSP & Dispatch Optimisation |
| Monike Ozeias Santos | [@monikeoz](https://github.com/monikeoz) | Pathfinding & Search |
| Richard Taiwo | [@richytaiwo](https://github.com/richytaiwo) | Knowledge Representation & Reasoning |
| Nada Abassi | [@Nadaaa72](https://github.com/Nadaaa72) | Simulation & Evaluation |
| Hania Amear | [@HaniaAmear25](https://github.com/HaniaAmear25) | Dashboard & System Integration |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [AI Problem Formulation](#2-ai-problem-formulation)
3. [System Architecture](#3-system-architecture)
4. [Knowledge Representation and Reasoning](#4-knowledge-representation-and-reasoning)
5. [Pathfinding and Search](#5-pathfinding-and-search)
6. [CSP and Dispatch Optimisation](#6-csp-and-dispatch-optimisation)
7. [Simulation and Scenarios](#7-simulation-and-scenarios)
8. [System Integration and Dashboard](#8-system-integration-and-dashboard)
9. [Evaluation and Testing](#9-evaluation-and-testing)
10. [Limitations and Future Improvements](#10-limitations-and-future-improvements)
11. [Conclusion](#11-conclusion)
12. [Individual Contributions](#12-individual-contributions)
13. [References](#13-references)
14. [Academic Integrity and AI Acknowledgement](#14-academic-integrity-and-ai-acknowledgement)

---

## 1. Introduction

**Contributors:** All team members 

### 1.1 Problem Background

Emergency resource allocation requires the coordination of limited responders under time-sensitive conditions. Research on emergency resource allocation in Europe discusses the potential of AI to improve coordination and allocation, while research on ambulance demand forecasting examines how machine learning can support resource planning (Kalogiannidis et al., 2026; Butsingkorn, Apichottanakul and Arunyanart, 2026). Our project addresses a different part of this problem: it uses symbolic reasoning, route search and constraint optimisation to allocate responders to known incidents in a simulated environment.

### 1.2 Project Aim and Objectives

The aim of this project is to develop an intelligent and explainable emergency response simulation that integrates knowledge representation and reasoning, heuristic search, and constraint satisfaction to support effective emergency resource allocation.

The main objectives of the project are to:

- Develop a rule-based knowledge system that infers incident priorities, response time targets and resource requirements from reported incident information.
- Implement A* and Dijkstra's algorithms to calculate shortest travel times between emergency responders and incident locations.
- Develop a constraint satisfaction approach that allocates responders according to resource capabilities, availability, reachability and incident priority.
- Evaluate the effectiveness and limitations of the selected AI techniques through predefined and randomly generated emergency scenarios.
- Integrate all AI components into a unified system with an interactive dashboard that visualises results and explains the reasoning behind allocation decisions.

### 1.3 Project Scope and Minimum Viable Product

The project focuses on emergency resource allocation within a simplified Dublin road network using synthetic incident and responder data. The system supports three main emergency categories: medical emergencies, fires and road traffic collisions.

The minimum viable product (MVP) consists of:

- An ontology and rule-based knowledge system for incident assessment.
- A weighted road network with A* and Dijkstra's pathfinding algorithms.
- A CSP-based resource allocation system with basic backtracking and greedy allocation as comparison approaches.
- Six predefined emergency scenarios covering normal operations, resource shortages, specialist requirements, road closures, competing resources and knowledge-intensive emergencies.
- A random scenario generator for broader system evaluation.
- A central integration pipeline and interactive Streamlit dashboard.
- Automated testing and comparative evaluation of the AI components.

The project is intended as an educational simulation rather than a production-ready emergency response system. Real-time traffic data, live emergency monitoring, continuous dynamic replanning and integration with existing emergency services are outside the current scope.

Road closures and changes in resource availability are instead represented through simulated scenarios, allowing the system to demonstrate how different conditions affect routing and allocation decisions.

### 1.4 Justification of AI Techniques

Emergency resource allocation involves multiple interconnected decisions that cannot be effectively addressed through a single AI technique. Three complementary approaches were therefore selected.

**Knowledge Representation and Reasoning**

Emergency reports contain information that must be interpreted before resources can be allocated. An ontology represents relationships between incident types, responder classes and capabilities, while rule-based forward chaining derives incident priorities, response time targets and resource requirements. This approach supports explainability by allowing decisions to be traced back to the facts and rules that produced them.

**Search and Pathfinding**

Emergency responders must reach incident locations efficiently while accounting for the structure and accessibility of the road network. Dijkstra's algorithm provides a reliable shortest-path baseline, while A* uses heuristic information to guide its search towards the destination. Comparing these algorithms allows the project to investigate the relationship between search efficiency, computational overhead and network size.

**Constraint Satisfaction and Optimisation**

Allocating the nearest available responder does not necessarily produce the best overall allocation when multiple incidents compete for limited or specialised resources. A CSP-based approach considers resource requirements collectively while enforcing capability, availability, reachability and unique assignment constraints.

Backtracking, Minimum Remaining Values (MRV) and forward checking are used to explore valid allocations. A priority-aware optimisation objective minimises unmet requirements before minimising weighted travel time. Greedy allocation and basic backtracking provide comparison approaches for evaluating the benefits and limitations of the CSP techniques.

Together, these three AI techniques address the central decisions of the system: determining what resources are required, calculating how quickly responders can reach incidents, and deciding how available resources should be allocated.

### 1.5 Response to Proposal Feedback

Following feedback on the initial project proposal, the team refined the project scope to prioritise the depth, justification and integration of the core AI techniques. Rather than attempting to develop a comprehensive emergency management platform, the project focused on a functional and technically justified minimum viable product.

| Feedback Area | Changes Implemented |
| :--- | :--- |
| Project scope was overly ambitious | Reduced the scope to a manageable emergency response simulation, with live monitoring and continuous dynamic replanning identified as future improvements. |
| Greater depth in knowledge representation and reasoning | Developed ontology-based capability inheritance, multi-stage forward chaining, priority conflict resolution and backward proof tracing. A knowledge-intensive scenario was introduced to demonstrate more complex inference. |
| Stronger justification for constraint satisfaction | Introduced competing resource and specialist requirement scenarios to demonstrate why greedy allocation can produce suboptimal results, even within a relatively small problem. |
| Integration of AI techniques | Implemented a central integration pipeline that connects incident assessment, travel-time calculation and resource allocation through consistent component interfaces. |
| Greater emphasis on core AI functionality | Designed the dashboard primarily as a tool for demonstrating and explaining AI decisions rather than treating visualisation as the main project objective. |

The revised scope enabled the team to concentrate on the technical implementation and evaluation of the selected AI techniques. The resulting system demonstrates how symbolic reasoning, search and constraint satisfaction can work together to solve a practical resource allocation problem within a controlled simulation environment.

---

## 2. AI Problem Formulation

**Contributors:** All team members 

### 2.1 Formal Problem Definition

The problem is to find emergency responders that are best for that scenario for multiple incidents while considering incident severity, resource requirements, vehicle availability and travel times.

The system consists of the following sets:

| Set | Description |
| :--- | :--- |
| Incidents (I) | A set of reported emergencies, including medical emergencies, fires and road collisions. |
| Responders (R) | A set of emergency vehicles with different capabilities, locations and availability. |
| Requirements (Q) | A set of individual resource requirements inferred by the knowledge base for each incident. |
| Road network (G) | A weighted graph where nodes represent locations, edges represent roads and weights represent estimated travel times. |

The inputs contain incident information, available responders, vehicle capabilities, road connections and road closures.

The system has to make decisions about incident priorities, what capabilities a responder needs, the best routes and which responders should be assigned to each requirement.

The desired outputs include incident assessments, reasoning explanations, calculated routes, estimated travel times, responder assignments and any unmet resource requirements.

The overall goal is to provide suitable emergency assistance while prioritising more severe incidents, reducing travel times and preventing responders from being assigned to multiple requirements at the same time.

### 2.2 AIMA-Inspired Problem Formulation

The system uses three complementary AI techniques, each with its own problem formulation. Knowledge representation and reasoning derives information from incident reports, pathfinding searches for efficient routes through the road network, and constraint satisfaction determines how available responders should be allocated.

| Element | Knowledge Representation and Reasoning | Pathfinding and Search | CSP and Dispatch Optimisation |
|---|---|---|---|
| **Initial state** | An incident report containing information such as emergency type, casualties, symptoms, hazards and trapped individuals. | The current location of an emergency responder. | An empty assignment, together with inferred resource requirements, available responders and calculated travel times. |
| **State representation** | Symbolic facts stored in working memory, alongside the rules used to derive new information. | Locations represented as nodes in a weighted road graph. | A partial assignment mapping individual resource requirements to eligible responders or `None` if unmet. |
| **Actions** | Match facts against IF-THEN rules and apply rules whose conditions are satisfied. | Travel between connected locations in the road network. | Assign an eligible, unused responder to a requirement or assign `None`. |
| **Transition model** | Conclusions from fired rules are added to working memory as new facts, which can activate further rules. | Move from the current node to an adjacent node, accumulating the travel time of the road used. | Extend the partial assignment. Forward checking removes an assigned responder from the remaining domains. |
| **Goal condition** | Reach a fixed point where no further facts can be inferred, producing a final incident assessment. | Reach the location of the incident. | Every resource requirement has a decision and all hard constraints are satisfied. |
| **Cost/objective** | No numerical path cost is used. The system derives supported conclusions and resolves competing priority candidates by selecting the highest priority. | Minimise the accumulated estimated travel time along the route. | Minimise unmet requirements in priority order (Critical, High, Medium and Low), followed by priority-weighted travel time. |

The three formulations are connected through the integration pipeline. The knowledge base determines incident priorities and resource requirements, which are used by the dispatch component. Pathfinding calculates the estimated travel times between responders and incidents, providing the dispatch component with the information needed to evaluate possible assignments. The CSP then produces the final responder allocation while respecting availability, capability, reachability and unique assignment constraints. This allows the three techniques to work together as part of one emergency response system.

### 2.3 Knowledge Reasoning Formulation

The knowledge representation and reasoning issue mainly aims on working out how severe an emergency is and checking the resources that are needed. The system gets incident information like emergency type, casualties, symptoms, hazards or if there is anyone trapped.

This information is given as symbolic facts and stored in working memory. IF-THEN rules fire when all their conditions are met, allowing new facts to be derived. For example, severe bleeding allows the system to identify a threat to life.

Forward chaining is used to apply rules repeatedly until there are no new facts that can be inferred, known as reaching a fixed point (Schoen-Phelan, 2026e; Schoen-Phelan, 2026f).

If multiple priority levels are created, conflict resolution is used to select the highest priority. If none are created, the system defaults to Low.

The reasoning goal is to produce an incident priority, target response time, required responder capabilities and explanations. These outputs are given to the constraint satisfaction section to assign suitable vehicles.

### 2.4 Pathfinding Formulation

The pathfinding problem is modelled as a search problem over a weighted road graph. Each location in the network represents a state, while travelling along a road to an adjacent location represents an action (Schoen-Phelan, 2026a).

- **Initial state:** The current location of an emergency responder.
- **State space:** All locations represented as nodes in the road graph.
- **Actions:** Travelling between connected locations using the available roads.
- **Transition model:** Moving from one location to an adjacent location through a connected road.
- **Goal state:** The location of the incident that the responder needs to reach.
- **Path cost:** The accumulated estimated travel time, in minutes, across all roads travelled.

The objective is to find a route from the responder's starting location to the incident location that minimises the total estimated travel time. Dijkstra's algorithm and A* search are used to solve this problem. Dijkstra explores routes based on their accumulated cost, while A* also considers a heuristic estimate of the remaining travel time to the destination (Russell and Norvig, 2021; Schoen-Phelan, 2026c).

The resulting shortest travel times are stored in a responder-to-incident travel-time matrix and passed to the CSP dispatch component to support resource allocation decisions.

### 2.5 Constraint Optimisation Formulation

The dispatch problem is formulated as a constraint optimisation problem (Schoen-Phelan, 2026k). The initial state is an empty assignment, and each subsequent state contains decisions for a subset of the inferred resource requirements. An action assigns an eligible, unused responder to an unassigned requirement or records it as unmet (`None`). The transition adds that decision to the partial assignment. A goal state contains a decision for every requirement and satisfies the hard constraints. Rather than accepting the first feasible goal, the solver selects the assignment that minimises unmet requirements in descending priority order, followed by priority-weighted travel time (Section 6.5).

### 2.6 Hard Constraints and Optimisation Objectives

The dispatch problem distinguishes between hard constraints, which determine whether an allocation is feasible, and optimisation objectives, which determine the quality of a feasible allocation. This follows the constraint satisfaction principles introduced by Russell and Norvig (2021).

The following hard constraints apply:

- A responder must be available before being considered for allocation.
- A responder must possess the required capability, either directly or through ontology inheritance.
- A finite, non-negative travel time must exist between the responder and the incident.
- Each responder can be assigned to at most one resource requirement.
- Each resource requirement receives either one eligible responder or `None`, representing an unmet requirement.

Among feasible allocations, the system minimises the following lexicographic objective:

`(Unmet Critical, Unmet High, Unmet Medium, Unmet Low, Priority-Weighted Travel Time)`

Priority ranks of 4, 3, 2 and 1 are assigned to Critical, High, Medium and Low incidents respectively. Weighted travel time is calculated by multiplying each assigned responder's travel time by the priority rank of its incident and summing these values.

This ensures that reducing travel time cannot take precedence over fulfilling higher-priority resource requirements. Response-time targets are evaluated separately rather than enforced as hard constraints, allowing assistance to be allocated even when the target cannot be achieved.

The implementation and objective function are discussed further in Section 6.

### 2.7 System Assumptions

The system uses simulated data rather than live emergency information. Six predefined scenarios are stored as JSON files in data/scenarios/, covering normal operations, resource shortages, specialist requirements, road closures, competing resources and knowledge-intensive incidents.

The simulation also supports randomly generated scenarios through simulation.py, with five incidents and five responders by default. A random seed allows the same scenarios to be generated again for consistent testing.

The following assumptions are made:

- Incident information, responder locations, vehicle availability and road conditions remain unchanged during each dispatch calculation.
- The number of available responders is limited, and each responder can only be assigned to one resource requirement at a time.
- Resource requirements can remain unmet if suitable responders are unavailable.
- The road network consists of seven locations and ten bidirectional roads before road closures are applied.
- Road weights represent predefined estimated travel times in minutes rather than live traffic conditions.
- Road closures are simulated by removing connections in both directions.
- Response targets are set to 8, 15, 30 and 60 minutes for Critical, High, Medium and Low priorities respectively.
- Response targets are used to evaluate dispatch performance rather than acting as hard constraints.

These assumptions simplify the emergency dispatch problem and allow the AI components to be tested under controlled and repeatable conditions. The system is designed for educational purposes rather than real-world emergency dispatch.

---

## 3. System Architecture

**Lead contributor:** Hania Amear  
**Supporting contributors:** All team members  

### 3.1 Architecture Overview

The system follows a modular architecture in which independently developed AI components communicate through a central integration pipeline. This separates knowledge representation, search and constraint optimisation while allowing their outputs to contribute to a single emergency response decision (Schoen-Phelan, 2026h).

The `run_pipeline()` function coordinates component execution, ensuring that each stage receives the required information before producing outputs for subsequent stages.

```mermaid
flowchart TD
    subgraph I["System Integration - run_pipeline()"]
        A[Simulation and Scenario Data]
        B[Knowledge Base - Forward Chaining]
        C[Pathfinding - A* and Dijkstra]
        D[CSP Dispatch]
        E[Integrated Results]

        A --> B
        A --> C
        A -->|Responder details| D
        B -->|Priorities and requirements| D
        C -->|Travel times| D
        D --> E
    end
    E --> F[Interactive Dashboard]
```

*Figure: System architecture showing the flow of information between the AI components.*

### 3.2 System Components and Responsibilities

| Component | Source Files | AI Technique | Responsibility |
| :--- | :--- | :--- | :--- |
| Simulation | `simulation.py` | Scenario modelling | Provides incidents, responders and environmental conditions. |
| Knowledge Representation | `knowledge_base.py`, `ontology.py`, `rules.py`, `inference_engine.py`, `knowledge_graph.py`, `logic_checks.py` | Symbolic reasoning and forward chaining | Infers priorities, resource requirements and response targets. |
| Pathfinding | `graph.py`, `pathfinding.py`, `travel_matrix.py` | A* and Dijkstra | Calculates shortest routes and travel times. |
| Dispatch | `csp.py`, `dispatch.py` | Constraint satisfaction and optimisation | Allocates eligible responders while respecting constraints. |
| Integration | `integration.py` | Component coordination | Validates inputs and connects AI modules through shared interfaces. |
| Dashboard | `app.py` | Decision visualisation and explainability | Presents assignments, reasoning traces, routes and algorithm comparisons. |
| Evaluation | `evaluation.py`, `tests/` | Experimental evaluation and testing | Measures algorithm performance and verifies system behaviour. |

### 3.3 Data Flow and Component Interfaces

The simulation module loads scenario data from JSON files containing incident reports, responder information and road closures. The integration pipeline validates these inputs against the road network before execution.

Incident reports are converted into `IncidentReport` objects and passed to `EmergencyKnowledgeBase.assess_all()`. The resulting assessments contain incident priorities, response targets, inferred capability requirements and reasoning traces.

The routing component receives the road graph and location dictionaries indexed by responder and incident identifiers. The `calculate_travel_matrix()` function returns nested dictionaries containing travel times in minutes. Unreachable destinations are represented by infinite travel costs.

The `dispatch()` function receives the assessments, responder details and travel-time matrix. It returns assignments, incident-level outcomes and optimisation metrics.

Consistent identifiers and capability names allow independently developed modules to exchange information without duplicating their underlying algorithms. The integration pipeline combines these outputs into a single result dictionary used by the dashboard and end-to-end integration tests. Individual AI components can also be evaluated independently.

### 3.4 Technologies and Repository Structure

Python is used throughout the system, with JSON providing structured scenario data. Streamlit supports the interactive dashboard (Streamlit, n.d.), Pandas presents tabular results (pandas, n.d.), and Folium with streamlit-folium provides geographical visualisation (Folium, n.d.; streamlit-folium, n.d.). Matplotlib supports evaluation charts (Matplotlib, n.d.), while pytest enables automated testing (pytest, n.d.).

The repository separates implementation files in `src/`, scenario data in `data/scenarios/`, automated tests in `tests/`, documentation in `docs/` and visual outputs in `assets/`.

Installation requirements and execution instructions are provided in the [README](../README.md).

---

## 4. Knowledge Representation and Reasoning

**Contributor:** Richard Taiwo ([@richytaiwo](https://github.com/richytaiwo))  

### 4.1 Overview and Design Justification

The Knowledge Representation and Reasoning (KRR) section decides the severity of an incident and what capabilities a responder needs for each emergency. I chose a symbolic method as the emergency dispatch system contains relationships between symptoms, hazards, priorities and resource requirements.

This method uses concepts that were covered in the Knowledge Driven AI module, such as expert systems, propositional logic, ontologies and forward chaining (Schoen-Phelan, 2026e; Schoen-Phelan, 2026f). Splitting domain knowledge from the inference engine lets rules be extended without changing the reasoning mechanism. It also helps decisions to be clearer and easier to explain.

### 4.2 Domain Ontology and Knowledge Graph

I created the domain vocabulary in ontology.py, which focuses on incident types, symptoms, hazards, priorities and responder capabilities.

The knowledge graph in knowledge_graph.py shows relationships using subject-predicate-object triples (Schoen-Phelan, 2026f). Some examples of this are;
- `("als_ambulance", "subClassOf", "bls_ambulance")`
- `("bls_ambulance", "provides", "bls")`
- `("als_ambulance", "provides", "als")`
- `("aerial_ladder", "subClassOf", "fire_engine")`

Class inheritance lets specialised vehicles to inherit capabilities from their parent classes. The graph helps pattern based queries through select(), relationship traversal with reachable() and breadth first search through bfs_path(). These methods let relationships and inherited capabilities to be found without manually duplicating information.

```mermaid
graph BT
    A[Ambulance] -->|subClassOf| V[Vehicle]
    F[Fire Appliance] -->|subClassOf| V
    R[Rescue Tender] -->|subClassOf| V

    BLS[BLS Ambulance] -->|subClassOf| A
    ALS[ALS Ambulance] -->|subClassOf| BLS

    FE[Fire Engine] -->|subClassOf| F
    AL[Aerial Ladder] -->|subClassOf| FE

    BLS -.->|provides| C1[BLS]
    ALS -.->|provides| C2[ALS]
    FE -.->|provides| C3[Fire Suppression]
    AL -.->|provides| C4[Aerial]
    R -.->|provides| C5[Rescue Tools]
    R -.->|provides| C6[Hazmat]
```

*Figure 4.1: Emergency vehicle ontology showing class relationships and responder capabilities.*


### 4.3 Symbolic Facts and Knowledge Base

The IncidentReport class stands for emergency information, such as casualties, symptoms, hazards and trapped individuals. Input validation stops unsupported values from entering the knowledge base.

The to_facts() method changes the incident information to facts, such as:
•	("incident_type", "C1", "collision")
•	("casualties", "C1", 3)
•	("symptom", "C1", "severe_bleeding")
•	("trapped", "C1", 2)
•	("hazard", "C1", "fuel_leak")
These facts work with the domain vocabulary and are kept in the inference engine’s working memory.

### 4.4 Rule Representation and Inference Rules

The rules in rules.py include conditions, conclusions, descriptions and optional numerical guards. Variables like ?i let the same rule be used for different incidents.

| Rule | IF | THEN |
|---|---|---|
| `life_threat_symptom_severe_bleeding` | Severe bleeding is present | Infer `life_threat` |
| `life_threat_trapped_in_collision` | Collision AND entrapment | Infer `life_threat` |
| `multiple_casualties` | Casualties >= 3 | Infer `multi_casualty` |
| `cand_critical_life_threat` | Life threat exists | Infer Critical priority candidate |

Intermediate facts let multiple rules improve on each other. Numerical guards such as “?n” and “>=” help to back comparisons without needed different rules for every casualty count.


### 4.5 Forward-Chaining Inference Mechanism

My inference engine uses forward chaining, a data-driven reasoning method (Schoen-Phelan, 2026e; Schoen-Phelan, 2026j). Rule conditions are paired against facts that already exist, variable have been binded to matching values and guards are evaluated.

When all conditions have been met, the rule’s conclusions are put into the working memory. Newly found facts can create more rules in later rounds. The process stops at a fixed point when no more facts can be found.

Inference happens in two stages. The first gains incident characteristics and priority candidates. After conflict resolution, the second gains conclusions that rely on what the final priority is.

The engine also supports fact queries and backward proof tracing with previously logged justifications instead of independent goal-driven backward chaining.

```mermaid
flowchart TD
    A[Incident Report] --> B[Validate and Convert to Facts]
    B --> C[Working Memory]
    C --> D[Match Rules and Evaluate Guards]
    D --> E{New Facts Derived?}
    E -->|Yes| F[Add New Facts]
    F --> C
    E -->|No| G[Fixed Point Reached]
    G --> H[Resolve Priority Candidates]
    H --> I[Assert Final Priority]
    I --> J[Second Forward-Chaining Phase]
    J --> K[Extract Resource Requirements]
    K --> L[Remove Superseded Requirements]
    L --> M[Final Incident Assessment]
    M --> N[CSP Dispatch]
    M --> O[Reasoning Explanations]
```

*Figure 4.2: Two-stage forward-chaining inference mechanism and integration with CSP dispatch.*


### 4.6 Priority Assessment and Conflict Resolution

Different rules can infer other priority candicates for the same incident. The resolve_priority() method gets the highest ranked candidate.

| Priority | Rank | Response target |
|---|---:|---:|
| Critical | 4 | 8 minutes |
| High | 3 | 15 minutes |
| Medium | 2 | 30 minutes |
| Low | 1 | 60 minutes |

If there was no priority candidate that was inferred, the incident falls back to Low priority. The resolved priority is put into working memory which allows response targets and priority dependent requirements to be inferred.
These marks and severity classes are not official emergency response protocols and are just simulation values.

### 4.7 Resource Inference and Capability Inheritance

The system infers requirements for basic life support (BLS), advanced life support (ALS), fire suppression, aerial assistance, rescue tools and dangerous material response.

Each requirement has an incident identifier, capability and slot number, such as C1:bls#2. This would be an additional BLS role for incident C1.

Multiple requirements are merged. When both ALS and BLS are inferred for the first medical role, the BLS requirement is replaced because ALS gives both capabilities. Other ambulance slots stay available for any incident that may contain multiple casualties.

### 4.8 Reasoning Traces and Explainability

The inference engine keeps track of the rules and facts that are used to derive conclusions. Methods such as explain_priority() and explain_requirement() give explanations for different decisions.

The logic_checks.py file also adds truth table entailment checks for certain derivations (Schoen-Phelan, 2026e; Schoen-Phelan, 2026j).

Reasoning explanations show why an incident received priority or needs a capability. Dispatch explanations show why a certain vehicle was chosen based on capability, availability or reachability.

### 4.9 Worked Reasoning Example

Using incident C1, a collision that has 3 casualties, severe bleeding, two trapped individuals and a fuel leak, the rules life_threat_symptom_severe_bleeding, entrapment_detected, multiple_casualties and escalating_hazard_fuel_leak derive the intermediate facts life_threat, entrapment, multi_casualty abd escalation.

Other rules will then create Critical, High and Medium priority candidates.  Conflict resolution selects critical which will give an eight minute response target.

From this, the resulting requirements are:
•	C1:als#1
•	C1:bls#2
•	C1:rescue_tools#1
•	C1:fire_suppression#1
This shows multi stage reasoning, going from incident facts to actionable requirements. Section 8.5 expands on this.

### 4.10 Integration with CSP Dispatch

Every inferred responder requirement turns into a CSP variable. Ontology derives capabilities choose which vehicles are better for each role, as well as availability and reachability checks.

The inferred priority also impacts the allocation objective, making sure that important requirements are given greater priority.

This integration joins symbolic reasoning with resource allocation while keeping the knowledge base and dispatch algorithms separate, which is expanded on in Section 6.
---

## 5. Pathfinding and Search

**Contributor:** Monike Ozeias Santos ([@monikeoz](https://github.com/monikeoz))  

### 5.1 Overview

The Pathfinding and Search component is responsible for calculating efficient routes between emergency responders and incident locations. It uses a weighted road graph to represent the simulated road network, where locations are represented as nodes and roads are represented as edges. Each edge has an estimated travel time in minutes.

Two shortest-path algorithms were implemented: Dijkstra's algorithm and A* search. Dijkstra's algorithm provides a baseline for finding the shortest route, while A* uses a heuristic to guide the search towards the destination. Both algorithms return the selected route, total estimated travel time, number of nodes explored, and execution time.

### 5.2 Weighted Road Network Representation

The road network was implemented in `src/graph.py` using a weighted graph data structure. The `RoadGraph` class stores locations in an adjacency dictionary, with each location connected to its neighbouring locations and the corresponding travel time.

Each location can also store geographical coordinates (latitude and longitude). These coordinates are used by the A* algorithm to calculate the estimated straight-line distance between locations.

The graph supports bidirectional roads, meaning that a connection can be travelled in both directions. Travel times are stored as edge weights, allowing the pathfinding algorithms to compare alternative routes and identify the route with the lowest total estimated travel time.

A sample network was created in `src/sample_network.py` to test the system. It contains seven locations, including emergency service bases, hospitals and incident locations, connected by ten bidirectional roads. The network uses simulated locations and estimated travel times rather than live road or traffic data.

The following diagram illustrates the sample weighted road network, including the connections between locations and their estimated travel times. All roads are bidirectional, and the edge weights represent travel times in minutes.

```mermaid
graph TD
    M["Mater Hospital"]
    S["St James's Hospital"]
    D["Dublin Fire Brigade HQ"]
    A["Ambulance Base North"]
    I1["Incident 1 - Smithfield"]
    I2["Incident 2 - O'Connell Street"]
    I3["Incident 3 - Rathmines"]

    M ---|"6 min"| A
    M ---|"5 min"| I2
    M ---|"8 min"| I1
    D ---|"5 min"| I1
    D ---|"7 min"| I2
    S ---|"8 min"| D
    S ---|"7 min"| I3
    I3 ---|"9 min"| I2
    A ---|"6 min"| I2
    A ---|"7 min"| I1
```

### 5.3 Dijkstra's Algorithm

Dijkstra's algorithm was implemented in `src/pathfinding.py`. It calculates the shortest path between a starting location and a destination by repeatedly selecting the unvisited node with the lowest known travel cost.

The algorithm maintains the shortest known distance to each node and updates these distances when a cheaper route is discovered through a neighbouring node. Once the destination is reached, the route is reconstructed using the recorded predecessor nodes.

Dijkstra's algorithm was used as the baseline for evaluating the performance of A*. It guarantees an optimal shortest path when all edge weights are non-negative, which is the case in the implemented road network (Russell and Norvig, 2021; Schoen-Phelan, 2026b).

### 5.4 A* Heuristic Design

The A* algorithm uses a heuristic function to estimate the remaining travel time from the current location to the destination (Schoen-Phelan, 2026c). The heuristic is calculated using the Haversine formula, which estimates the straight-line geographical distance between two coordinates.

The heuristic is defined as:

\[
h(n) = \frac{d(n, goal)}{v_{\max}} \times 60
\]

Where:
- \(d(n, goal)\) is the Haversine distance between the current location and the destination, measured in kilometres.
- \(v_{\max}\) is the assumed maximum speed of 60 km/h.
- The result is converted into minutes to match the travel-time weights used by the graph.

The heuristic is admissible because straight-line distance cannot exceed the distance travelled along the road network (Schoen-Phelan, 2026c). Using a maximum assumed speed of 60 km/h also ensures that the estimated travel time does not exceed the actual travel time represented by the road connections in the sample network.

The heuristic is also consistent for the current sample network, as the estimated travel time between connected locations does not exceed the corresponding edge travel time. This was verified against all ten road connections in the sample network.

When geographical coordinates are unavailable, the implementation returns a heuristic value of zero. This allows A* to continue operating without geographical estimates, effectively behaving like Dijkstra's algorithm for those estimates (Schoen-Phelan, 2026c).

### 5.5 Travel Time Matrix

The travel time matrix was implemented in `src/travel_matrix.py`. Its purpose is to calculate the estimated travel time from each emergency responder to each incident.

The function `calculate_travel_matrix()` accepts a road graph, a dictionary of responders, a dictionary of incidents, and the selected pathfinding algorithm. It supports both A* and Dijkstra's algorithms.

The output is a nested dictionary containing the estimated travel time for every responder and incident combination. This allows the system to compare how quickly different emergency responders can reach different incidents.

If a destination cannot be reached, its travel time is represented as infinity. This makes unreachable routes distinguishable from valid routes.

The responder and incident dictionaries use their respective identifiers as keys and their locations in the road graph as values. This allows the routing function to identify the starting node for each responder and the destination node for each incident.

For example, a responder entry maps a responder ID to the location where that responder is based, while an incident entry maps an incident ID to the location where the incident occurred. These locations must correspond to nodes in the road graph.

The resulting matrix can then be accessed using the responder ID and incident ID to retrieve the estimated travel time between them. This structure provides the CSP dispatch component with a consistent way to compare the travel costs of assigning different responders to incidents.

### 5.6 Algorithm Comparison and Evaluation

To evaluate the two pathfinding algorithms, a comparison module was developed in `src/algorithm_comparison.py`.

The comparison measures three main metrics:

- **Execution time:** the average time taken by each algorithm to calculate a route.
- **Nodes explored:** the average number of nodes visited during the search.
- **Travel time:** the total estimated travel time of the selected route.

The benchmark was performed across all responder and incident combinations in the sample network. Each algorithm was executed 100 times per journey, with an initial warm-up execution excluded from the measurements. Average execution times were then calculated to reduce the impact of individual timing variations.

Both algorithms returned identical shortest travel times for all 12 responder and incident combinations.

The results were as follows:

| Metric | A* Search | Dijkstra's Algorithm |
| :--- | ---: | ---: |
| Average execution time (ms) | 0.01125 | 0.00467 |
| Average nodes explored | 3.42 | 3.92 |

A* explored approximately 12.8% fewer nodes than Dijkstra's algorithm. However, Dijkstra's algorithm was faster in terms of average execution time in this particular test.

This result demonstrates that exploring fewer nodes does not necessarily mean an algorithm will execute faster, particularly when using a small graph where processing overhead can have a significant impact. The sample network is relatively small, so these results should not be treated as evidence that one algorithm will always outperform the other on larger road networks.

### 5.7 Testing

Unit tests were developed to verify the correctness of the pathfinding algorithms, travel-time matrix and algorithm comparison implementation.

The tests cover:

- Finding valid shortest paths using Dijkstra and A*.
- Calculating the correct total travel time.
- Handling unreachable destinations.
- Handling unknown starting locations and destinations.
- Handling cases where the starting location is already the destination.
- Validating the A* heuristic and maximum speed parameter.
- Calculating travel times for multiple responders and incidents.
- Supporting both A* and Dijkstra algorithms.
- Rejecting invalid algorithm selections.
- Comparing the results of both algorithms.

The three pathfinding-related test files contain 20 tests in total: 9 in `test_pathfinding.py`, 5 in `test_travel_matrix.py` and 6 in `test_algorithm_comparison.py`.

Following integration with the other project components, the complete repository test suite contained 167 passing tests, with no failures, on 29 November 2026.

The full test suite can be executed using:

```bash
python -m pytest -q
```

### 5.8 Limitations and Integration

The pathfinding component was integrated with the team's CSP dispatch component through the central integration pipeline in `src/integration.py`.

The routing component receives responder and incident identifiers mapped to their respective graph locations. The `calculate_travel_matrix()` function calculates the estimated travel time between every responder and incident combination using either A* or Dijkstra's algorithm.

The resulting nested dictionary is passed to Lea's `dispatch()` function alongside the incident assessments and responder information. The CSP uses these travel times when evaluating eligible responder assignments. Unreachable routes are excluded from the CSP allocation domains.

The integrated system was tested across six predefined scenarios: Normal, Competing Resources, Knowledge Intensive, Road Closure, Shortage and Specialist.

The CSP successfully assigned 28 out of 32 resource requirements across these scenarios, achieving an overall allocation rate of 87.5%. All requirements were assigned in the Normal, Competing Resources, Knowledge Intensive and Road Closure scenarios. Some requirements remained unassigned in the Shortage and Specialist scenarios due to resource limitations.

The integration demonstrates how the three AI components work together: the knowledge base determines what resources are required, the pathfinding component calculates how quickly responders can reach incidents, and the CSP determines how available resources should be allocated.

The current implementation uses a small simulated road network with estimated travel times. It does not use live traffic information or real-world emergency response data. Road closures are simulated by modifying the graph before dispatch rather than dynamically changing routes while responders are travelling.

Future improvements could include expanding the road network, incorporating real road data and traffic conditions, and implementing dynamic replanning when road conditions change.

## 6. CSP and Dispatch Optimisation

**Contributor:** Lea Stanisavljevic ([@bytelea](https://github.com/bytelea))  

### 6.1 Overview and Design Justification

Dispatch is implemented in [`src/csp.py`](../src/csp.py) and exposed through [`src/dispatch.py`](../src/dispatch.py). Selecting the nearest responder independently for each requirement can reserve a specialist vehicle for a general task and leave another requirement unmet. Constraint optimisation instead considers the combined allocation. The implementation applies the CSP concepts covered in lab 5, including backtracking, Minimum Remaining Values (MRV) and forward checking, adapted to permit shortages and optimise feasible assignments (Schoen-Phelan, 2026d).

```mermaid
flowchart TD
    A["Knowledge Base<br/>Incident priorities and resource requirements"]
    B["Pathfinding<br/>Responder-to-incident travel-time matrix"]
    C["Available Responders<br/>Capabilities and availability"]

    A --> D
    B --> D
    C --> D

    subgraph CSP["CSP Dispatch Optimisation"]
        D["Construct Variables and Domains"]
        D --> E["Apply Hard Constraints"]
        E --> F["Backtracking Search"]
        G["Minimum Remaining Values"] -.-> F
        H["Forward Checking"] -.-> F
        F --> I["Evaluate Lexicographic Objective"]
        I --> J["Select Best Feasible Allocation"]
    end

    J --> K["Dispatch Interface"]
    K --> L["Dashboard and Evaluation"]

    classDef input fill:#e8f0fe,stroke:#4267a8,color:#172b4d
    classDef process fill:#e6f4ea,stroke:#388e5c,color:#173d29
    classDef heuristic fill:#fff3dc,stroke:#c58b32,color:#684710
    classDef output fill:#f0e8fa,stroke:#8055ad,color:#42265f

    class A,B,C input
    class D,E,F,I,J process
    class G,H heuristic
    class K,L output
```

*Figure: CSP dispatch optimisation workflow, illustrating how knowledge-based reasoning, travel-time calculations and responder capabilities are combined to produce feasible, priority-aware resource allocations.*

### 6.2 Formal CSP Representation

#### Variables

The CSP is represented by $(X,D,C)$: variables, domains and constraints (Russell and Norvig, 2021; Schoen-Phelan, 2026d). Each variable $x_j \in X$ represents one inferred resource requirement, not an entire incident. For example, `Incident 1:bls#1` represents the first Basic Life Support (BLS) requirement at Incident 1. Multiple slots allow one incident to require several responders.

#### Domains

The domain of each CSP variable consists of all eligible responders that can fulfil the corresponding resource requirement, together with `None`, which represents an unmet requirement.

A responder is included in the domain only if:

- **Availability:** The responder is currently available.
- **Capability:** The responder provides the required capability, either directly or through ontology inheritance.
- **Reachability:** A finite, non-negative travel time exists between the responder and the incident.

For example, a BLS requirement may have the following domain:

`D(Incident 1:bls#1) = {Ambulance 1, Ambulance 2, None}`

Eligible responders are ordered by increasing travel time, with responder identifiers used to break ties. `None` is placed last so that real responders are considered first.

Negative travel times for otherwise eligible responders are rejected as invalid inputs.

#### Hard Constraints

Every real assignment must satisfy availability, capability and reachability. For distinct variables $j,k$, if both assignments are real responders, $x_j\ne x_k$. This prevents double-booking across all incidents and slots. `None` may occur repeatedly: an unmet requirement is a valid outcome under resource scarcity, whereas an incompatible or duplicate assignment is invalid.

#### Optimisation Preferences

Constraint optimisation distinguishes hard constraints from preferences (Schoen-Phelan, 2026k). Among feasible assignments, higher-priority unmet requirements are minimised before lower-priority ones. Travel cost breaks ties between assignments with identical unmet counts. This distinction prevents a short journey from being preferred at the expense of a higher-priority requirement.

### 6.3 Knowledge Base and Ontology Integration

The knowledge base supplies incident assessments containing inferred priorities and resource requirements. Domain construction queries `DISPATCH_ONTOLOGY.capabilities_of_class()` rather than matching vehicle names directly. An ALS ambulance inherits BLS capability, while an aerial ladder inherits fire suppression capability from the fire engine class. These inherited capabilities create overlapping domains. The routing component supplies the responder to incident travel time matrix (unreachable responders are excluded). Dispatch therefore depends on symbolic reasoning and route search, rather than a separate hard coded allocation policy.

### 6.4 Allocation Algorithms

#### Basic Backtracking

The recursive solver starts with an empty assignment, selects the first unassigned variable, tries consistent domain values and undoes each decision after exploring its descendants (Schoen-Phelan, 2026d). Every complete feasible assignment is scored, retaining the best one. It does not stop at the first feasible solution.

#### Minimum Remaining Values (MRV)

MRV selects the unassigned variable with the fewest currently consistent real responders, adapting the minimum remaining values heuristic to the dispatch problem (Schoen-Phelan, 2026d). `None` is excluded from this count because it does not provide service. Ties are broken by higher incident priority, then role identifier. This prioritises constrained requirements, such as a specialist role with only one eligible vehicle.

#### Forward Checking

After assigning a real responder, forward checking copies the domains and removes that responder from all remaining unassigned domains. This applies the domain-filtering principle of forward checking (Schoen-Phelan, 2026d). Copying prevents changes from leaking into other search branches. The `None` option means domains do not become empty solely because real responders run out. Forward checking filters redundant candidate values but does not independently prune additional recursive states in the measured scenarios.

#### Greedy Baseline

Greedy allocation processes requirements in descending priority order, breaking ties by role identifier, and selects the nearest consistent responder. Unlike backtracking, it never revisits earlier decisions. It provides a fast baseline for assessing whether global optimisation improves allocation quality.

### 6.5 Lexicographic Optimisation Objective

The CSP evaluates each complete assignment using a five-element score:

`(Unmet Critical, Unmet High, Unmet Medium, Unmet Low, Weighted Travel Time)`

The objective is to minimise this score in lexicographic order, meaning that the elements are compared from left to right.

| Priority | Weight |
| :--- | ---: |
| Critical | 4 |
| High | 3 |
| Medium | 2 |
| Low | 1 |

The optimisation follows this order:

1. Minimise unmet Critical requirements.
2. Minimise unmet High requirements.
3. Minimise unmet Medium requirements.
4. Minimise unmet Low requirements.
5. Minimise priority-weighted travel time.

Weighted travel time is calculated by multiplying each assigned responder's travel time by the corresponding incident's priority weight and summing the results.

For example, consider two possible allocation scores:

- **Assignment A:** `(0, 0, 0, 0, 40)`
- **Assignment B:** `(0, 0, 1, 0, 20)`

Assignment A is preferred because it satisfies every resource requirement, even though its weighted travel time is higher. Assignment B leaves one Medium priority requirement unmet.

Python's built-in tuple comparison supports this optimisation directly, without requiring an arbitrary penalty value for unmet requirements (Python Software Foundation, n.d.).

Coverage is measured per resource requirement rather than per fully served incident. Simulated response targets are evaluated separately and are not enforced as hard constraints or included directly in the optimisation objective.

### 6.6 Justification for CSP and Worked Allocation Example

The controlled test `test_csp_outperforms_greedy()` in [`tests/test_csp.py`](../tests/test_csp.py) contains two Medium priority BLS requirements:

| Responder | Incident 1 (min) | Incident 2 (min) |
| :--- | ---: | ---: |
| Ambulance 1 | 2 | 3 |
| Ambulance 2 | 4 | Unreachable |

Greedy assigns Ambulance 1 to Incident 1 because it's closer, leaving Incident 2 without a reachable unused ambulance. CSP assigns Ambulance 2 to Incident 1 and Ambulance 1 to Incident 2, serving both requirements. The scores are `(0, 0, 1, 0, 4)` for greedy and `(0, 0, 0, 0, 14)` for CSP. Although the latter has a higher weighted travel cost, it's lexicographically better because no requirement is unmet. This demonstrates why CSP is useful even for small problems. Section 9.6 evaluates the same principle in the integrated scenarios.

### 6.7 Dispatch Interface and Explainability

`dispatch(assessments, responders, travel_times, algorithm="csp")` supports `csp`, `backtracking` and `greedy`. It returns role-level assignments, incident service statuses and metrics including coverage counts, travel costs, objective score, recursive nodes and execution time. For example, the normal scenario explains that Ambulance 1 provides ALS, is available and can reach Incident 2 in five minutes. Unassigned roles are explicitly reported as unmet (their explanations do not provide a complete proof of why every alternative was rejected).

### 6.8 Computational Complexity

With $n$ requirements and at most $m$ eligible real responders per requirement, the search tree has an upper bound of $O((m+1)^n)$ nodes, excluding the additional work at each node. The solver is exact for the defined static model because it explores every feasible complete assignment and retains the minimum score. MRV changes variable ordering and forward checking filters domains (neither removes the exponential worst case) (Schoen-Phelan, 2026d). The structure of constraints and the overlap between domains also affect search difficulty (Schoen-Phelan, 2026i). Their overhead and observed search effort are evaluated in Section 9.6.

---

## 7. Simulation and Scenarios

**Contributor:** Nada Abassi ([@Nadaaa72](https://github.com/Nadaaa72))  

### 7.1 Simulation Environment and Data Representation

The simulation (`src/simulation.py`) creates the input for the whole system: the incidents, the responders and any closed roads. Scenarios are stored as JSON files in `data/scenarios/`, so new ones can be added without changing code.

It uses Monike's Dublin road network (Section 5.2), which has four bases (Mater Hospital, St James's Hospital, Dublin Fire Brigade HQ and Ambulance Base North) and three incident locations (Smithfield, O'Connell Street and Rathmines).

A **responder** has a starting location, a vehicle class from Richard's ontology (for example `als_ambulance` or `fire_engine`) and whether it is available. An **incident** has a location and a report using the same fields as Richard's `IncidentReport`, such as type, casualties, symptoms and hazards. We agreed these formats as a group so the IDs are the same in every module.

`close_road()` removes a road in both directions on a copy of the map, so the original network is never changed. `check_scenario()` lists any unknown locations, unknown vehicle classes or invalid reports before a scenario is used.

### 7.2 Predefined Scenarios

| Scenario | Inputs | What it tests |
| :--- | :--- | :--- |
| Normal | House fire, cardiac arrest and fracture; 4 responders (1 ALS, 2 BLS, 1 fire engine) | Baseline: enough responders for all 4 roles |
| Resource shortage | 5 medical incidents, two of them Critical (cardiac arrest and stroke); same 4 responders | Two Critical incidents need ALS but only one ALS ambulance exists, and there are 5 roles for 4 responders |
| Specialist resources | Collision with a trapped casualty and fuel leak, and a large high-rise fire; adds a rescue tender and an aerial ladder | Specialist capabilities, and a vehicle (the aerial ladder) that can fill two different roles |
| Road closure | Same as normal, with the Mater Hospital to O'Connell Street road closed | Whether routing finds another route and how much longer it takes |
| Competing resources | A small office fire at Smithfield and a high-rise fire at O'Connell Street; 3 vehicles (1 aerial ladder near Smithfield, 2 fire engines at the Mater) | Whether greedy wastes the only aerial ladder on the closer fire when the high-rise needs it |
| Knowledge-intensive | A 3-car crash (2 trapped, severe bleeding, fuel leak, hazmat) and a large fire in an occupied high-rise (gas leak, structural collapse, someone trapped); 10 responders | Lots of rules working together to set the priority and requirements, and whether every specialist role can be covered |

We added the last two after Bianca's feedback on our proposal. Competing resources is there to show why we need a CSP even when the problem is small, and knowledge-intensive is there to show how much the knowledge base is doing. Measured results are in Section 9.7.

### 7.3 Random Scenario Generation

`generate_scenario(num_incidents, num_responders, seed)` creates random scenarios. Each incident is randomly a medical incident, fire or collision, and the details are filled in to suit that type (for example a fire gets a size, building type and hazards). Everything is picked from the ontology vocabulary, so every incident is valid. The first two responders are always an ALS ambulance and a fire engine so every scenario has something that can help. The rest are random, with BLS ambulances picked more often. We tested 300 seeds and every scenario was valid and ran through the knowledge base and routing without errors.

The main limitation is that incident types are equally likely, which is probably not realistic (see Section 10.4).

### 7.4 Reproducibility and Experimental Design

The same seed always produces the same scenario, so any generated case can be recreated by calling `generate_scenario()` with its seed (this is tested by `test_same_seed_gives_same_scenario`). In the evaluation, every algorithm is run on exactly the same assessments, responders and travel-time matrix, so the only thing that changes between runs is the algorithm.

### 7.5 Simulation Integration

1. `make_reports()` turns each incident into an `IncidentReport` for the knowledge base.
2. `create_scenario_graph()` builds the road network with any closed roads removed.
3. `responder_locations()` and `incident_locations()` give the `{id: location}` format used by `calculate_travel_matrix()`.
4. `available_responders()` passes only available responders to `dispatch()`.

Because of these helper functions, none of the other modules had to be changed to use the simulation data. `src/evaluation.py` uses the same steps to run every experiment.

---

## 8. System Integration and Dashboard

**Contributor:** Hania Amear ([@HaniaAmear25](https://github.com/HaniaAmear25))  

### 8.1 Integration Design

System integration was implemented in src/integration.py through a central run_pipeline() function, connecting simulation, knowledge representation, pathfinding and constraint satisfaction. Consistent incident identifiers, responder identifiers and capability names ensure compatibility between components. The modular design allows individual algorithms to be modified and tested independently. The pipeline returns incident assessments, road network data, travel times, assignments and performance metrics for dashboard presentation.

### 8.2 End-to-End System Execution

The pipeline loads and validates the selected scenario before constructing incident reports for knowledge-based assessment. Forward chaining determines incident priorities, response targets and resource requirements. A* or Dijkstra calculates responder-to-incident travel times, which are passed to the selected dispatch algorithm alongside assessments and responder information.

Invalid scenarios raise an error, while unavailable responders and insufficient resources are handled through dispatch constraints. Execution instructions are provided in the README.

### 8.3 Dashboard and User Interaction

An interactive dashboard was developed in app.py using Streamlit, Pandas and Folium. Users can select six predefined scenarios, two routing algorithms and three dispatch approaches: CSP, basic backtracking and greedy.

Four tabs present Dispatch, Reasoning, Routing and Comparison outputs. The interactive Folium map displays incident locations, responders, simulated road connections, selected routes and road closures over an OpenStreetMap background (OpenStreetMap contributors, n.d.).

### 8.4 Decision Explanations and System Outputs

The dashboard supports explainable AI by displaying inferred priorities, resource requirements, forward-chaining rounds, fired rules and assignment explanations. Response-target indicators identify successful, delayed and unassigned responses.

The comparison tab evaluates dispatch algorithms using identical assessments, responders and travel times, presenting resource coverage, optimisation scores, search nodes and execution times.

### 8.5 Complete Worked System Example

In the normal scenario, Incident 2 represents a medical emergency at O'Connell Street involving one casualty experiencing cardiac arrest.

Forward chaining identifies a life-threatening condition, infers an Advanced Life Support (ALS) requirement and assigns Critical priority with an eight-minute response target. The knowledge-based reasoning process is explained in Section 4.9.

A* produces the following travel-time matrix:

| Responder | Incident 1 | Incident 2 | Incident 3 |
| :--- | ---: | ---: | ---: |
| Ambulance 1 | 8 | 5 | 14 |
| Ambulance 2 | 13 | 15 | 7 |
| Ambulance 3 | 7 | 6 | 15 |
| Fire Engine 1 | 5 | 7 | 15 |

*All travel times are measured in minutes.*

CSP assigns Ambulance 1 to Incident 2 because it is available and possesses the required ALS capability. Section 6.6 discusses the justification for CSP and its advantages over greedy allocation.

The integrated system satisfies all four resource requirements, achieving 100% coverage with a combined travel time of 24 minutes.

Under the road closure scenario, Ambulance 1's travel time increases from five to twelve minutes. The dashboard highlights the alternative route and missed response target.

This demonstrates how simulation, knowledge representation, pathfinding, constraint satisfaction and dashboard integration work together to produce and explain emergency response decisions.

![Normal scenario routing](../assets/dashboard/normal_routing.png)

*Figure: Normal scenario showing the five-minute route to Incident 2.*

![Road closure scenario routing](../assets/dashboard/road_closure_routing.png)

*Figure: Alternative route following a road closure, increasing travel time to twelve minutes.*

---

## 9. Evaluation and Testing

**Lead contributor:** Nada Abassi  
**Supporting contributors:** All team members  

### 9.1 Evaluation Objectives

We wanted the evaluation to answer these questions:

1. Do the reasoning, routing and allocation give correct results when they run together?
2. Does A* find the same routes as Dijkstra while exploring fewer nodes?
3. When does the CSP give a better allocation than greedy, and when is greedy good enough?
4. How does the system behave when there aren't enough responders, when specialist vehicles are needed, or when a road is closed?

### 9.2 Experimental Methodology

All experiments are in `src/evaluation.py` and can be run with:

```bash
python -m src.evaluation
```

This prints every results table and saves them as CSV files, with the charts, in `assets/evaluation/`.

Each scenario goes through the same pipeline as the real system: knowledge base assessment, road closures, travel-time matrix, then `dispatch()` with CSP (backtracking with MRV and forward checking), plain backtracking and greedy. All three algorithms get exactly the same inputs.

- **Predefined scenarios:** the 6 scenarios in Section 7.2.
- **Random scenarios:** 40 scenarios with 5 incidents and 5 responders, using seeds 0 to 39.
- **Repeats:** routing times are averaged over 20 runs per journey. Dispatch times are from a single run, so they are only a rough guide.
- **Environment:** Python 3.14.2 on Windows 11.

### 9.3 Evaluation Metrics

| Metric | What it tells us |
| :--- | :--- |
| Roles assigned / unassigned | How many required roles got a responder |
| Critical roles unmet | Roles at Critical incidents left without a responder |
| Fully served incidents | Incidents where every role was covered |
| Roles within target | Assigned responders that arrive within the incident's target response time |
| Total travel time | All assigned travel times added up (minutes) |
| Priority-weighted travel time | Each travel time multiplied by the priority rank (Low = 1 up to Critical = 4), added up |
| Score | Lea's lexicographic score: unmet roles by priority (Critical first), then weighted travel time. Lower is better |
| Double bookings | Responders given more than one role (should always be 0) |
| Nodes explored / runtime | Search effort and time for each algorithm |

When comparing CSP and greedy we use the full score, not weighted travel time on its own. Weighted travel time alone isn't fair if one algorithm covers fewer roles, because leaving a role empty would make its travel time look lower.

### 9.4 Pathfinding Evaluation

**Contributor:** Monike Ozeias Santos

The pathfinding component was evaluated by comparing A* and Dijkstra's algorithms using the simulated road network and the six predefined emergency scenarios.

As reported in Section 5.6, both algorithms returned identical shortest travel times for all 12 responder-to-incident combinations in the benchmark. A* explored fewer nodes on average (3.42 compared with 3.92 for Dijkstra), representing a reduction of approximately 12.8%. However, Dijkstra had a lower average execution time (0.00467 ms compared with 0.01125 ms for A*).

These results show that A* reduced the search effort measured by nodes explored, but the additional heuristic calculation meant it was slower on this small graph. The benchmark therefore does not establish that A* is faster; the relative performance may differ on larger networks.

The Road Closure scenario also demonstrated the routing component's ability to find an alternative route. Closing the road between Mater Hospital and O'Connell Street increased Ambulance 1's estimated travel time to Incident 2 from 5 to 12 minutes. As Incident 2 had an eight-minute response target, the alternative route exceeded that target.

Overall, the evaluation shows that both algorithms calculate equivalent shortest routes on the current network, while the choice between them involves a trade-off between nodes explored and execution time.

### 9.5 Knowledge Representation and Reasoning Evaluation

**Contributor:** Richard Taiwo

The knowledge representation and reasoning section was evaluated with different emergency scenarios to see whether the system could correctly identify incident priorities and resource requirements. The test goes over medical emergencies, fires and road collisions all at different levels of severity.

| Test scenario | Expected priority | Actual priority | Expected resource count | Result |
|---|---|---|---:|---|
| Cardiac arrest | Critical | Critical | 1 | Pass |
| Minor injury | Low | Low | 1 | Pass |
| Chest pain | High | High | 1 | Pass |
| High-rise fire | Critical | Critical | 5 | Pass |
| Collision with entrapment and fuel leak | Critical | Critical | 4 | Pass |
| Collision without injuries | Low | Low | 0 | Pass |
| Blocked road | Medium | Medium | 0 | Pass |
| Mass casualty incident | Critical | Critical | 5 | Pass |

All 24 tests passed, showing that the reasoning component behaved as expected across the tested scenarios. However, these results only confirm correctness within the implemented simulation rules and do not guarantee accuracy in real-world emergency situations.

I tested conflict resolution with an occupied building and a medium sized fire. I expected that High and Medium priority would be created, and High being chosen as the final priority.

Capability inheritance was checked by seeing whether an ALS ambulance could give both ALS and BLS capabilities and whether an aerial ladder could give both aerial assistance and fire suppression. The tests also checked whether unnecessary bls requirements are removed when replaced by ALS.

I tested the inference engine to see whether rules could fire across many rounds and if reasoning stopped happening when no new facts could be derived. I made sure to add explanation checks to see that conclusions can be traced back to the rules and facts that supported them.

Negative test cases involved incident types that were invalid, unsupported symptoms, negative casualty numbers and facts that couldn’t be derived. These tests see if invalid information is rejected and unsupported conclusions are not created.

One limitation is that the system can only reason with the facts and rules that are given to it. Even though the tests are designed to go over many different emergency situations, they cant ensure that every real world emergency would be assessed correctly. The priority and resource requirements are also based on simplified rules rather than official emergency dispatch rules.

### 9.6 CSP and Dispatch Evaluation

**Contributor:** Lea Stanisavljevic

#### Allocation Correctness

The 14 tests in [`tests/test_csp.py`](../tests/test_csp.py) cover domain eligibility, inherited capabilities, double-booking, forward-checking domain non-mutation, priority handling, multiple resource slots, empty inputs and integrated allocation. Six additional scenario-based tests in [`tests/test_csp_ablation.py`](../tests/test_csp_ablation.py) check all four heuristic configurations. They independently reconstruct the objective, verify complete role decisions, availability, capability, finite non-negative travel times and unique responder use, and compare scores with basic exhaustive backtracking. The complete project suite passed all 167 tests. The regenerated evaluation also recorded zero double-bookings for all three dispatch algorithms across the six predefined scenarios.

#### CSP vs Greedy

| Scenario | CSP roles assigned | Greedy roles assigned | CSP score | Greedy score |
| :--- | ---: | ---: | :--- | :--- |
| Competing resources | 3/3 | 2/3 | `(0,0,0,0,40)` | `(0,0,1,0,20)` |
| Knowledge-intensive | 10/10 | 9/10 | `(0,0,0,0,324)` | `(1,0,0,0,264)` |
| Normal | 4/4 | 4/4 | `(0,0,0,0,70)` | `(0,0,0,0,70)` |
| Road closure | 4/4 | 4/4 | `(0,0,0,0,98)` | `(0,0,0,0,98)` |
| Shortage | 3/5 | 3/5 | `(1,0,0,1,47)` | `(1,0,0,1,47)` |
| Specialist | 4/6 | 4/6 | `(0,2,0,0,93)` | `(0,2,0,0,93)` |

*Source: [`dispatch.csv`](../assets/evaluation/dispatch.csv), regenerated using the final integrated system.*

CSP achieved a strictly better objective in two predefined scenarios and matched greedy in the other four. In the knowledge intensive case, greedy's lower weighted travel cost is misleading because it leaves a Critical aerial requirement unmet. CSP covers all ten roles, although two assigned roles exceed their simulated response targets. Across the 40 seeded random scenarios, CSP achieved a better score in 19 (47.5%) and tied in 21 (52.5%), with no worse scores. See Section 9.7 for the wider scenario evaluation.

#### Backtracking vs MRV and Forward Checking

An ablation study isolates the effects of the two CSP heuristics. [`src/csp_ablation.py`](../src/csp_ablation.py) compares basic backtracking, MRV only, forward checking only and both combined. Each configuration receives identical prepared inputs, runs once for warm-up and is measured ten times, rotating execution order. This gives 240 measured executions and 24 excluded warm-up runs. Solver time includes variable and domain construction but excludes upstream reasoning and route computation. The recorded environment was Python 3.14.6 on macOS.

| Scenario | Basic BT | MRV only | FC only | MRV + FC | Reduction with MRV |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Competing resources | 32 | 30 | 32 | 30 | 6.25% |
| Knowledge-intensive | 113,844 | 103,023 | 113,844 | 103,023 | 9.51% |
| Normal | 67 | 61 | 67 | 61 | 8.96% |
| Road closure | 67 | 61 | 67 | 61 | 8.96% |
| Shortage | 109 | 103 | 109 | 103 | 5.50% |
| Specialist | 149 | 143 | 149 | 143 | 4.03% |

All four configurations matched the exhaustive baseline's objective score in every scenario. MRV reduced recursive node counts by 4.03-9.51% (forward checking alone produced no reduction). This is consistent with the implementation: the basic consistency check already rejects reused responders before recursion, and `None` prevents domain wipeout when real responders run out. The experiment measures recursive nodes, not individual candidate checks.

#### Search Effort and Execution Time

| Scenario | Basic BT (ms) | MRV only (ms) | FC only (ms) | MRV + FC (ms) |
| :--- | ---: | ---: | ---: | ---: |
| Competing resources | 0.1703 | 0.2009 | 0.2089 | 0.2352 |
| Knowledge-intensive | 436.7575 | 545.2430 | 745.3942 | 792.7976 |
| Normal | 0.3238 | 0.3966 | 0.4295 | 0.4968 |
| Road closure | 0.3195 | 0.3939 | 0.4407 | 0.4664 |
| Shortage | 0.4851 | 0.7550 | 0.7123 | 0.7877 |
| Specialist | 0.7213 | 0.9196 | 0.9186 | 1.2976 |

![CSP heuristic ablation: recursive nodes and median execution time](../assets/evaluation/csp_ablation.png)

*Source: [`csp_ablation.csv`](../assets/evaluation/csp_ablation.csv). Times are medians of ten runs (the chart uses logarithmic axes).*

Basic backtracking was faster in every measured scenario. In the knowledge-intensive case, MRV plus forward checking explored 10,821 fewer nodes but took approximately 81.5% longer. The repeated consistency checks required by MRV and the domain copying required by forward checking introduce overhead that outweighed the node savings in this implementation. The results distinguish search effort from elapsed time and do not establish that the heuristics improve runtime at larger scales. The default CSP configuration exposes both techniques, while basic backtracking and greedy remain available for comparison. The experiment can be reproduced with `python -m src.csp_ablation`.

### 9.7 Scenario-Based Evaluation

**Contributor:** Nada Abassi

#### Predefined Scenario Results

| Scenario | Roles assigned | Critical roles unmet | Roles within target | Total travel time (min) |
| :--- | ---: | ---: | ---: | ---: |
| Normal | 4 / 4 | 0 | 4 | 24 |
| Shortage | 3 / 5 | 1 | 3 | 25 |
| Specialist | 4 / 6 | 0 | 4 | 25 |
| Road closure | 4 / 4 | 0 | 3 | 31 |
| Competing resources | 3 / 3 | 0 | 3 | 20 |
| Knowledge-intensive | 10 / 10 | 0 | 8 | 81 |

These are the CSP results. CSP, plain backtracking and greedy gave the same allocation on the first four scenarios, but greedy did worse on the two new ones (explained below). No responder was ever double-booked. Results for every algorithm are in `assets/evaluation/dispatch.csv`, and the role-by-role assignments, including unmet roles, are in `assets/evaluation/assignments.csv`.

![Roles covered by each algorithm](../assets/evaluation/dispatch.png)

#### Competing Resources

Only 2 incidents and 3 vehicles. The small office fire at Smithfield needs one fire engine, and the high-rise fire at O'Connell Street needs an aerial ladder and a fire engine. The aerial ladder starts at Dublin Fire Brigade HQ, the closest base to Smithfield.

| Role | CSP | Greedy |
| :--- | :--- | :--- |
| Incident 1 fire suppression (small fire) | Fire Engine 1 (8 min) | Aerial Ladder 1 (5 min) |
| Incident 2 aerial (high-rise) | Aerial Ladder 1 (7 min) | **Nobody** |
| Incident 2 fire suppression (high-rise) | Fire Engine 2 (5 min) | Fire Engine 1 (5 min) |
| **Roles covered** | **3 / 3 (100%)** | **2 / 3 (67%)** |

Greedy fills roles one at a time with the closest vehicle that can do the job. The aerial ladder counts as a fire engine in the ontology and it's the closest one to the small fire, so greedy sends it there, and then the high-rise has no ladder. The CSP looks at all the roles together and keeps the ladder for the high-rise. Greedy's travel time is lower (10 minutes against 20), but only because it left a role empty. So even with 2 incidents the CSP matters. The problem isn't the size, it's that one vehicle can do two jobs.

#### Knowledge-Intensive Emergency

| Incident | Priority | Rules fired | Forward chaining rounds | Requirements worked out |
| :--- | :--- | ---: | ---: | :--- |
| 3-car crash | Critical | 18 | 6 | ALS, BLS, fire suppression, hazmat, rescue tools |
| High-rise fire | Critical | 17 | 6 | ALS, aerial ladder, 2 × fire suppression, rescue tools |

The trace shows the rules working together. Severe bleeding, being unconscious and being trapped in a crash each prove a threat to life. The crash matches Critical, High and Medium priority rules and conflict resolution picks Critical. Because an ALS ambulance also provides BLS (ontology inheritance), the first BLS requirement is dropped. The full trace is in `assets/evaluation/knowledge_intensive_trace.txt`.

The CSP covers all 10 roles. Greedy covers 9 and leaves a **Critical** role empty for the same reason as above: it sends the ladder to cover the crash's fuel leak, so the high-rise has no ladder. 8 of the 10 CSP assignments arrive within the 8 minute target. The other 2 come from across the city and take 15 minutes.

#### Seeded Random Scenario Results

| Result (full score) | Scenarios |
| :--- | ---: |
| CSP better | 19 |
| Tied | 21 |
| Greedy better | 0 |

![CSP vs greedy on 40 random scenarios](../assets/evaluation/random_dispatch.png)

CSP was better in 19 of the 40 cases and never worse. When it won, the weighted travel time was about 14% lower, and in seed 11 it also left one fewer High priority role unmet. The random scenarios needed 9.8 roles on average for 5 responders, compared to about one role per responder in the first four predefined scenarios, so there was a lot more competition for vehicles. Full results are in `assets/evaluation/random_dispatch.csv`.

#### Resource Shortages and Response Targets

![Capabilities needed vs responders able to provide them](../assets/evaluation/demand.png)

In the **shortage** scenario, both Critical incidents need the only ALS ambulance, so one is left unmet and 3 of 5 roles are covered. In the **specialist** scenario, three fire suppression roles compete for two vehicles, so 4 of 6 are covered. One vehicle can provide several capabilities but only fill one role, so the "all roles" bars compare the total roles with the total responders.

#### Road Closure Impact

| Responder | Incident | Before (min) | After (min) | Extra (min) |
| :--- | :--- | ---: | ---: | ---: |
| Ambulance 1 | Incident 2 | 5 | 12 | +7 |
| Ambulance 1 | Incident 3 | 14 | 21 | +7 |

The closure changed travel times but not the assignments. Incident 2 is a Critical cardiac arrest with an 8 minute target. Ambulance 1 is the only ALS ambulance, so it still goes, but now takes 12 minutes and misses the target. One closed road was enough because there was no backup ALS ambulance.

### 9.8 End-to-End Integration Testing

**Contributor:** Hania Amear

End-to-end integration testing verified that the simulation, knowledge base, pathfinding and dispatch components exchange data correctly through the `run_pipeline()` function in `src/integration.py`.

The integration tests in `tests/test_integration.py` check the following:

| Test Case | Expected Outcome | Result |
| :--- | :--- | :--- |
| Predefined scenarios | All six scenarios execute successfully | Passed |
| Responder allocation | No responder is assigned more than once | Passed |
| Critical incident | An eligible ALS ambulance is assigned | Passed |
| Road closure | Travel time increases when a road becomes unavailable | Passed |
| Specialist requirements | Responders satisfy the required specialist capabilities | Passed |
| Competing resources | CSP satisfies 3/3 requirements compared with greedy's 2/3 | Passed |
| Knowledge-intensive scenario | Correct priorities and resource requirements are inferred | Passed |
| Routing consistency | A* and Dijkstra produce equivalent travel times in the normal scenario | Passed |

The complete pipeline was executed using:

```bash
python -m src.integration
```

All six scenarios executed successfully, with results consistent with the scenario-based evaluation in Section 9.7.

Manual dashboard testing also confirmed correct route visualisation, road closure highlighting and updated travel times.

Following the integration of the final team changes, all 167 automated tests passed with no failures, confirming successful component integration. Further automated testing details are provided in Section 9.9.

### 9.9 Automated Test Suite

**Contributors:** All team members

The full suite is run with:

```bash
python -m pytest -q
```

| Test file | What it checks | Passed |
| :--- | :--- | ---: |
| `test_pathfinding.py` | Dijkstra and A* routes and costs, unreachable and unknown locations | 9 |
| `test_travel_matrix.py` | Responder-to-incident travel times with both algorithms | 5 |
| `test_algorithm_comparison.py` | A* and Dijkstra give the same travel times, and the comparison output | 6 |
| `test_csp.py` | Domains, capability inheritance, no double booking, priority handling, CSP vs greedy | 14 |
| `test_csp_ablation.py` | Backtracking, MRV only, forward checking only and both combined give the same best score | 6 |
| `test_integration.py` | The full pipeline on the predefined scenarios | 18 |
| `test_reasoning.py` | Priorities, rule chains, conflict resolution, forward and backward chaining, entailment and ontology inheritance | 24 |
| `test_simulation.py` | Every scenario is valid, road closures, the random generator and seeds, knowledge-intensive reasoning | 48 |
| `test_evaluation.py` | Evaluation results, expected outcomes for every scenario, assignments and inference traces | 37 |
| **Total** | | **167** |

All 167 tests passed and none failed on the final run (29 November 2026). Some tests run once per scenario or seed, which is why the passed count is higher than the number of test functions. The knowledge base is tested directly in `test_reasoning.py`, and its outputs on our scenarios (priorities, requirements, rules fired and ALS replacing BLS) are also checked in `test_simulation.py` and `test_evaluation.py`.

### 9.10 Discussion and Interpretation of Results

**Contributors:** All team members (suggested coordinator: Nada)

Overall the system did what we set out to do. All the components work together, every scenario runs from incident facts through to an explained allocation, and nothing was ever double-booked.

**When is greedy good enough?** When there's roughly one role per responder and no vehicle is needed for two jobs, greedy gives the same answer as the CSP, which was the case in our first four scenarios. In that situation the CSP doesn't add much.

**When does the CSP add value?** When several roles compete for the same vehicles. The competing resources scenario shows this with only 2 incidents and 3 vehicles, the knowledge-intensive scenario shows greedy leaving a Critical role empty, and in the random scenarios CSP was better 19 times out of 40 and never worse. This answers the question of why we need a CSP for a small problem. It's not about size, it's about vehicles that can do more than one job.

**Why fewer nodes doesn't mean faster.** A* explored fewer nodes than Dijkstra but was slower. Similarly, MRV with forward checking explored fewer nodes than plain backtracking (103,023 against 113,844 in the knowledge-intensive scenario) but had a higher median execution time (0.793 against 0.437 seconds across ten measured runs). This demonstrates that the computational overhead of applying heuristics can outweigh the benefits of exploring fewer nodes in the scenarios tested.

**The knowledge base drives everything.** The CSP can only be as good as the requirements it's given. In the knowledge-intensive scenario it's the rules that decide there's a fuel leak needing fire cover and a high-rise needing a ladder, and that is what creates the competition for the aerial ladder.

**How far the evidence goes.** All the data is synthetic, the map has only seven locations, the random comparison uses 40 seeds of one size, and the dispatch timings are from single runs. The results show the techniques work and when they help, but they haven't been tested on real emergency data.

---

## 10. Limitations and Future Improvements

**Contributors:** All team members  

### 10.1 Knowledge Representation Limitations

**Contributor:** Richard Taiwo

The knowledge base uses simplified rules and assumptions instead of official emergency response protocols. Priority levels, response time targets and resource requirements are defined for the simulation beforehand and do not represent emergencies in real world settings.

The system also only has access to the knowledge provided in its rules, meaning it cannot reason for situations that it have not been outlined in the rules. In the rules, only medical emergencies, fires and road collisions are supported, so anything outside of that will not be accounted for. 

I believe I could improve in the future by creating a bigger knowledge base to work with more emergency types, as well as using real emergency response data found online to improve the rules. I believe I could also add a way to handle uncertain or incomplete incident information in the future as well (Schoen-Phelan, 2026g).

### 10.2 Pathfinding Limitations

**Contributor:** Monike Ozeias Santos

The pathfinding component currently operates on a small simulated road network containing seven locations and ten bidirectional roads. Although this is sufficient to demonstrate Dijkstra's and A* algorithms, it does not represent the complexity of Dublin's real road network.

- The edge weights represent estimated travel times rather than actual journey times. The calculations do not account for changing traffic conditions, congestion or other factors that could affect emergency response times.
- A* uses a Haversine-based heuristic to estimate the remaining travel time, assuming a maximum speed of 60 km/h. The effectiveness of this heuristic depends on the assumption being appropriate for the road network and its travel-time weights.
- Road closures can be simulated by modifying the graph before dispatch, but the system does not currently support live traffic updates or dynamic route recalculation while responders are travelling.

Future improvements could include expanding the network using real Dublin road data, incorporating live traffic information into travel-time estimates and introducing dynamic replanning when road conditions change.

### 10.3 CSP Scalability and Optimisation Limitations

**Contributor:** Lea Stanisavljevic

The solver performs exhaustive search without objective-based branch-and-bound pruning, limiting scalability as resource requirements and overlapping domains increase. The ablation study shows that heuristic overhead can exceed search-node savings. The model also treats dispatch as a static snapshot: a responder serves at most one role, without modelling service duration, subsequent availability or coordinated arrival times. Its objective prioritises individual unmet requirements rather than complete incident service or response-target compliance. Future work could introduce safe lexicographic lower bounds for pruning and compare the current solver with a minimum-cost matching formulation for this restricted assignment model. These improvements would require further validation since the current system is just an educational simulation, not an operational emergency dispatch policy.

### 10.4 Simulation and Data Limitations

**Contributor:** Nada Abassi

- All inputs are synthetic and the map is small, with only three incident locations, so incidents sometimes share a location.
- Random scenarios are valid but not always realistic. Incident types are equally likely, which probably isn't how real emergency calls are spread out.
- Each scenario is one moment in time. Incidents don't arrive over time and responders don't become free again.
- Roads are closed before dispatch. Closing a road while a responder is already travelling (dynamic replanning) wasn't implemented.
- The random comparison uses 40 seeds of one size (5 incidents, 5 responders). We kept it small because plain backtracking gets slow with many roles, so the results haven't been tested on larger cases.

### 10.5 Integration Limitations

**Contributor:** Hania Amear

The dashboard operates on individual simulation snapshots, requiring users to rerun the pipeline when scenarios or algorithms change.

The Folium map visualises simulated graph connections rather than verified street-level navigation. Its OpenStreetMap background also requires internet access.

Response-target indicators identify delays after resource allocation but do not enforce response deadlines during dispatch.

Future improvements could include automatic simulation updates, real-world road network integration and more detailed error handling within the dashboard.

## 11. Conclusion

**Contributors:** Lea Stanisavljevic 

This project successfully developed a knowledge-driven emergency response system that integrates knowledge representation, automated reasoning, informed search and constraint optimisation within a simulated Dublin road network.

The knowledge base uses symbolic facts, ontology inheritance and forward chaining to determine incident priorities and resource requirements. A* and Dijkstra’s algorithms calculate estimated travel times, while the CSP component uses these results to produce feasible and priority-aware resource allocations. The integrated dashboard provides a visual representation of these decisions and their outcomes.

Experimental results demonstrated the benefits and limitations of the selected AI techniques. In the competing-resources scenario, CSP fulfilled all three resource requirements compared with two using greedy allocation. In the knowledge-intensive scenario, CSP fulfilled all ten requirements, while greedy fulfilled nine. Across the 40 seeded random scenarios, CSP produced better objective scores in 19 cases and matched greedy in the remaining 21.

The heuristic experiments also demonstrated that reducing search nodes does not necessarily improve execution time, highlighting the importance of practical evaluation alongside theoretical analysis. All 167 automated tests passed in the recorded final test run.

The project achieved its revised minimum viable product by integrating explainable reasoning, route planning and resource allocation into a functional system. Although the implementation remains limited to simulated scenarios and static dispatch decisions, it provides a foundation for future improvements in scalability, dynamic replanning and emergency resource management.

---

## 12. Individual Contributions

**Contributors:** All team members  

| Team Member | Primary Responsibility | Completed Contributions |
| :--- | :--- | :--- |
| Lea Stanisavljevic | CSP & Dispatch Optimisation | Designed the constraint optimisation model, including resource-level variables, capability-based domains, hard constraints and the lexicographic objective function. Developed the backtracking solver, MRV and forward checking heuristics, greedy allocation baseline and dispatch interface. Contributed 14 allocation tests and six scenario-based ablation tests. Conducted 240 measured experimental runs to evaluate heuristic performance, generated comparative charts and CSV results, regenerated shared evaluation assets and verified the integrated test suite. Contributed substantially to the planning, development and writing of the initial project proposal, including defining the project scope, selecting AI techniques, establishing team responsibilities and delegating tasks. Supported ongoing project coordination and progress monitoring. Conducted academic research to support the theoretical foundations of the project, identified relevant academic sources and incorporated references and in-text citations throughout the report. Also contributed to problem formulation, technical documentation, interpretation of experimental results, README improvements and presentation preparation. |
| Monike Ozeias Santos | Pathfinding & Search | Implemented the weighted road graph, Dijkstra and A* search algorithms, Haversine-based heuristic and responder-to-incident travel-time matrix. Developed algorithm comparison benchmarks and unit tests. Integrated the routing component with the simulation and CSP dispatch pipeline, supporting all six emergency scenarios.
| Richard Taiwo | Knowledge Representation & Reasoning | Developed the knowledge base, ontology, inference rules and forward-chaining engine. Implemented priority assessment, resource inference and reasoning explanations, and created 24 automated tests to evaluate the reasoning component. |
| Nada Abassi | Simulation & Evaluation | Built the simulation module, six scenarios and the seeded random generator. Wrote the evaluation (routing, shortages, road closures, CSP vs greedy) and 85 tests. Wrote report Section 7 and most of Section 9 |
| Hania Amear | System Integration, Testing & Dashboard Development |Designed and implemented the central integration pipeline connecting simulation, knowledge-based reasoning, pathfinding and CSP dispatch. Established consistent component interfaces, validated scenario inputs and developed end-to-end regression tests covering all six scenarios. Implemented algorithm comparisons, reasoning explanations, response-target indicators and interactive Folium route visualisations within the Streamlit dashboard. Contributed to system architecture, technical documentation and integration validation. |

---

## 13. References

### Academic Literature

- Butsingkorn, T., Apichottanakul, A. and Arunyanart, S. (2026) 'An integrated machine learning method for enhancing emergency response planning', *Decision Analytics Journal*, 19, article 100714. Available at: https://doi.org/10.1016/j.dajour.2026.100714
- Kalogiannidis, S., Spinthiropoulos, K., Chatzitheodoridis, F., Parris, D. and Valsamopoulos, A. (2026) 'Machine learning applications in emergency resource allocation in Europe: A systematic review and future research agenda', *Machine Learning and Knowledge Extraction*, 8, article 182. Available at: https://doi.org/10.3390/make8070182
- Russell, S. J. and Norvig, P. (2021) *Artificial Intelligence: A Modern Approach*. 4th edn. Pearson. Available at: https://aima.cs.berkeley.edu/

### TU Dublin Teaching Materials

- Schoen-Phelan, B. (2026a) *Knowledge-driven AI: Topic 1: Foundations of AI and Problem Solving*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026b) *Knowledge-driven AI: Topic 2: Uninformed Search*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026c) *Knowledge-driven AI: Topic 3: Informed Search and Heuristics*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026d) *Knowledge-driven AI: Topic 5: Constraint Satisfaction Problems*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026e) *Knowledge-driven AI: Topic 7: Knowledge Representation (Logic)*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026f) *Knowledge-driven AI: Topic 8: Knowledge Graphs and Expert Systems*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026g) *Knowledge-driven AI: Topic 9: Reasoning under Uncertainty*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026h) *Knowledge-driven AI: Topic 10: Planning and Integration*. AINL3001 lecture slides. Technological University Dublin.
- Schoen-Phelan, B. (2026i) *CSP Structure Example*. AINL3001 supplementary teaching material. Technological University Dublin.
- Schoen-Phelan, B. (2026j) *Student Exercises: Knowledge Representation and Logic*. AINL3001 tutorial material. Technological University Dublin.
- Schoen-Phelan, B. (2026k) *University Timetabling CSP Example*. AINL3001 teaching exercise. Technological University Dublin.

### Software and Framework Documentation

- Folium (n.d.) *Folium Documentation*. Available at: https://python-visualization.github.io/folium/latest/
- Matplotlib (n.d.) *Matplotlib Documentation*. Available at: https://matplotlib.org/stable/
- OpenStreetMap contributors (n.d.) *Copyright and Licence*. Available at: https://www.openstreetmap.org/copyright
- pandas (n.d.) *pandas Documentation*. Available at: https://pandas.pydata.org/docs/
- pytest (n.d.) *pytest Documentation*. Available at: https://docs.pytest.org/
- Python Software Foundation (n.d.) *The Python Language Reference: Expressions, Comparisons*. Available at: https://docs.python.org/3/reference/expressions.html#comparisons
- Streamlit (n.d.) *Streamlit Documentation*. Available at: https://docs.streamlit.io/
- streamlit-folium (n.d.) *Streamlit-Folium Component*. Available at: https://github.com/randyzwitch/streamlit-folium

---

## 14. Academic Integrity and AI Acknowledgement

**Contributors:** All team members  

| Team Member | AI Tools Used (if any) | Nature of Assistance |
| :--- | :--- | :--- |
| Lea Stanisavljevic | ChatGPT | Used as a support tool throughout the project to assist with brainstorming, problem formulation, understanding AI algorithms, implementation guidance, debugging, testing, interpreting experimental results and documentation drafting. All AI-assisted outputs were reviewed and tested. |
| Monike Ozeias Santos | ChatGPT | Used as a support tool for explaining programming concepts, troubleshooting errors, debugging assistance, understanding testing and integration issues, and reviewing documentation. The implementation of the pathfinding algorithms, graph, travel-time matrix and tests was carried out by me. |
| Richard Taiwo | ChatGPT | AI was used as a support tool to help plan the reasoning approach, assist with code development and formatting, identify and resolve errors, and improve the structure and wording of the report. |
| Nada Abassi | Claude (Anthropic) | Helped me plan my approach, organise my report sections and understand concepts I wasn't sure about. I also used it as support when writing simulation.py and evaluation.py. I made the decisions about what to build, and I reviewed and tested everything against my teammates' code. |
| Hania Amear | Used to support integration planning, code development, debugging, testing, improve structure of report. I made decisions regarding the integration architecture, dashboard design and functionality, and reviewed, adapted and tested the implementation to ensure compatibility with my teammates' components. |
