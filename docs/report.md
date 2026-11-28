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

> **Draft writing guidance - remove this note and the word-count targets before final submission.** Aim for approximately 4,950-6,850 words across the whole report, excluding references, front matter, tables, diagrams and code examples. These are flexible team planning targets, not a word limit in the assignment brief. Write only what is needed to explain and evidence the implementation. Use actual results, cite sources used, and distinguish implemented features from planned improvements. The suggested leads should coordinate shared sections and obtain team approval. Comments beneath headings are editing prompts and do not render on GitHub.

## 1. Introduction

**Contributors:** everyonne 
**Suggested length:** 350-450 words total

### 1.1 Problem Background

<!-- Introduce the problem of coordinating multiple incidents and limited emergency responders. Explain why this is a knowledge-driven AI problem rather than simply a route-finding task. -->

### 1.2 Project Aim and Objectives

<!-- State the central aim and measurable objectives: infer priorities and requirements, calculate routes, allocate eligible responders and explain decisions. -->

### 1.3 Project Scope and Minimum Viable Product

<!-- Describe the final educational simulation, supported incident types, synthetic data and simplified road network. Identify excluded features such as live traffic and operational emergency advice. Distinguish scenario recalculation from continuous dynamic replanning. -->

### 1.4 Justification of AI Techniques

<!-- Briefly explain why symbolic reasoning, informed search and constraint optimisation are appropriate and how they complement one another. Leave algorithm details to Sections 4–6. -->

### 1.5 Response to Proposal Feedback

<!-- Use Bianca's exact feedback from Brightspace to create a concise table: concern | change made | implementation evidence or report section. Address scope, depth of knowledge representation, justification for CSP and technical integration responsibilities. Do not invent quotations or claim unverified changes. Link the original and revised proposal if available. -->

---

## 2. AI Problem Formulation

**Contributors:** everyone 
**Suggested length:** 350-500 words total

### 2.1 Formal Problem Definition

<!-- Define inputs, decisions and desired outputs for the system. Specify the sets of incidents, responders, resource requirements and weighted road network. -->

### 2.2 AIMA-Inspired Problem Formulation

<!-- Use a concise table comparing knowledge reasoning, pathfinding and dispatch. Explicitly identify initial state, state representation, actions, transition model, goal condition and cost/objective where applicable. Explain which components derive facts, which find paths and which optimise assignments. -->

### 2.3 Knowledge Reasoning Formulation

<!-- Richard: describe initial incident facts, rule firing, derived facts, priority conflict resolution, termination and the reasoning goal. -->

### 2.4 Pathfinding Formulation

<!-- Monike: describe locations as states, road traversals as actions, destination as goal and accumulated edge weights as path cost. -->

### 2.5 Constraint Optimisation Formulation

<!-- Lea: describe partial assignments as states, assignment of an eligible responder or None as actions, and a complete feasible decision as the goal. Explain why the best goal state is selected using an objective function. -->

### 2.6 Hard Constraints and Optimisation Objectives

<!-- Distinguish feasibility from preferences. Explain availability, capability, reachability and unique allocation; then describe priority-ordered unmet requirements and weighted travel time. Refer to Section 6 for the exact objective. -->

### 2.7 System Assumptions

<!-- Document simulated data, static inputs during a dispatch calculation, resource limits and any assumptions about graph weights and response targets. -->

---

## 3. System Architecture

**Lead contributor:** Hania Amear  
**Supporting contributors:** All team members  
**Suggested length:** 250-350 words total

### 3.1 Architecture Overview

<!-- Insert a Mermaid diagram or original diagram of the implemented pipeline: simulation feeds knowledge reasoning and routing; inferred requirements, responder details and travel matrix feed dispatch; results feed the interface and evaluation. Verify the diagram against final code. -->

### 3.2 System Components and Responsibilities

<!-- Use a concise table of components, source files, AI techniques and responsibilities. -->

### 3.3 Data Flow and Component Interfaces

<!-- Describe concrete inputs and outputs, including incident assessments, capability requirements, responder locations, travel matrix indexing and dispatch results. Explain how integration works, not just how files are organised. -->

### 3.4 Technologies and Repository Structure

<!-- List actual dependencies and relevant directories. Link to README for detailed installation and run instructions. -->

---

## 4. Knowledge Representation and Reasoning

**Contributor:** Richard Taiwo ([@richytaiwo](https://github.com/richytaiwo))  
**Suggested length:** 700-900 words total

### 4.1 Overview and Design Justification

<!-- Explain why explicit symbolic knowledge is central to this project and how it relates to the module. -->

### 4.2 Domain Ontology and Knowledge Graph

<!-- Explain subject-predicate-object triples, class relationships, capability inheritance, graph queries and traversal where implemented. Include a small ontology diagram or actual triples. -->

### 4.3 Symbolic Facts and Knowledge Base

<!-- Show how an incident report is represented as facts. Use actual fact names and describe their relationship to the domain model. -->

### 4.4 Rule Representation and Inference Rules

<!-- Include representative implemented IF-THEN rules, including intermediate facts, multi-condition rules and numerical guards. Explain why the rules were designed this way. -->

### 4.5 Forward-Chaining Inference Mechanism

<!-- Explain matching, variable bindings, applying rules, adding facts and termination. Explain any distinct inference stages and proof/query mechanism actually implemented. -->

### 4.6 Priority Assessment and Conflict Resolution

<!-- Explain priority candidates, selection of the highest priority and handling of conflicting or absent candidates. Discuss response targets as simulation values, not official protocols. -->

### 4.7 Resource Inference and Capability Inheritance

<!-- Describe inferred resource slots, multiple requirements, ALS/BLS relationship and removal of superseded requirements where implemented. -->

### 4.8 Reasoning Traces and Explainability

<!-- Describe how the system records the facts and rules supporting a conclusion. Distinguish rule-based explanations from dispatch eligibility explanations. -->

### 4.9 Worked Reasoning Example

<!-- Show an actual input, fired rules, intermediate facts, priority and resulting resource requirements. Reference the full-system example in Section 8.5. -->

### 4.10 Integration with CSP Dispatch

<!-- Explain how the inference output becomes CSP variables and how ontology-derived capabilities determine domain eligibility. Keep allocation algorithm details in Section 6. -->

---

## 5. Pathfinding and Search

**Contributor:** Monike Ozeias Santos ([@monikeoz](https://github.com/monikeoz))  
**Suggested length:** 600–800 words total (existing text may exceed this; do not remove useful evidence solely to meet the target)

### 5.1 Overview

The Pathfinding and Search component is responsible for calculating efficient routes between emergency responders and incident locations. It uses a weighted road graph to represent the simulated road network, where locations are represented as nodes and roads are represented as edges. Each edge has an estimated travel time in minutes.

Two shortest-path algorithms were implemented: Dijkstra's algorithm and A* search. Dijkstra's algorithm provides a baseline for finding the shortest route, while A* uses a heuristic to guide the search towards the destination. Both algorithms return the selected route, total estimated travel time, number of nodes explored, and execution time.

### 5.2 Weighted Road Network Representation

The road network was implemented in `src/graph.py` using a weighted graph data structure. The `RoadGraph` class stores locations in an adjacency dictionary, with each location connected to its neighbouring locations and the corresponding travel time.

Each location can also store geographical coordinates (latitude and longitude). These coordinates are used by the A* algorithm to calculate the estimated straight-line distance between locations.

The graph supports bidirectional roads, meaning that a connection can be travelled in both directions. Travel times are stored as edge weights, allowing the pathfinding algorithms to compare alternative routes and identify the route with the lowest total estimated travel time.

A sample network was created in `src/sample_network.py` to test the system. It contains seven locations, including emergency service bases, hospitals and incident locations, connected by ten bidirectional roads. The network uses simulated locations and estimated travel times rather than live road or traffic data.

<!-- Optional: include a labelled diagram of the actual weighted graph. -->

### 5.3 Dijkstra's Algorithm

Dijkstra's algorithm was implemented in `src/pathfinding.py`. It calculates the shortest path between a starting location and a destination by repeatedly selecting the unvisited node with the lowest known travel cost.

The algorithm maintains the shortest known distance to each node and updates these distances when a cheaper route is discovered through a neighbouring node. Once the destination is reached, the route is reconstructed using the recorded predecessor nodes.

Dijkstra's algorithm was used as the baseline for evaluating the performance of A*. It guarantees an optimal shortest path when all edge weights are non-negative, which is the case in the implemented road network.

### 5.4 A* Search and Heuristic Design

A* search was also implemented in `src/pathfinding.py`. It uses the same weighted road graph as Dijkstra's algorithm but introduces a heuristic to guide the search towards the destination.

The heuristic estimates the remaining travel time using the Haversine formula, which calculates the straight-line geographical distance between two coordinates on the Earth's surface. This distance is converted into an estimated travel time using an assumed maximum speed of 60 km/h.

The algorithm combines the known travel cost from the starting location with the estimated remaining cost to prioritise which node to explore next. This helps guide the search towards promising routes rather than exploring every possible direction.

The heuristic assumes that 60 km/h is an upper bound on the average speed represented by the simulated road connections. This assumption is important for maintaining the optimality of the search.

<!-- Monike: add f(n) = g(n) + h(n), define each term and verify the heuristic assumptions against the implemented graph. Explain admissibility and, if relevant to the implementation, consistency. -->

### 5.5 Travel Time Matrix

The travel time matrix was implemented in `src/travel_matrix.py`. Its purpose is to calculate the estimated travel time from each emergency responder to each incident.

The function `calculate_travel_matrix()` accepts a road graph, a dictionary of responders, a dictionary of incidents, and the selected pathfinding algorithm. It supports both A* and Dijkstra's algorithms.

The output is a nested dictionary containing the estimated travel time for every responder and incident combination. This allows the system to compare how quickly different emergency responders can reach different incidents.

If a destination cannot be reached, its travel time is represented as infinity. This makes unreachable routes distinguishable from valid routes.

<!-- Monike: clarify that the dictionaries map responder/incident IDs to graph locations; add an actual matrix excerpt if useful. -->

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

<!-- Monike: add reproducible benchmark instructions and test environment if known. Section 9.4 should refer here rather than repeat this table. -->

### 5.7 Testing

Unit tests were created to verify the correctness of the pathfinding and travel matrix implementations.

The tests cover:

- Finding valid shortest paths.
- Calculating the correct total travel time.
- Handling unreachable destinations.
- Handling unknown starting locations and destinations.
- Handling a starting location that is already the destination.
- Validating the A* heuristic and maximum speed parameter.
- Calculating travel times for multiple responders and incidents.
- Supporting both A* and Dijkstra's algorithms.
- Rejecting invalid algorithm selections.
- Comparing the results of both algorithms.

The project currently contains 20 passing tests across the pathfinding, travel matrix and algorithm comparison test files.

The full test suite was executed using `pytest`, with all 20 tests passing successfully.

<!-- Monike: before submission, clarify that 20 is the earlier component test count, not the current full repository total. Record the final full-suite result in Section 9.9. -->

### 5.8 Limitations and Integration

The current implementation uses a small simulated road network with estimated travel times. It does not currently use live traffic information, real road data or changing traffic conditions.

Future improvements could include integrating real road network data, incorporating live traffic conditions into edge weights, and expanding the network to include more locations and emergency responders.

The pathfinding component is also intended to work alongside the team's responder allocation component. Further integration will allow the calculated travel time matrix to support the allocation of emergency responders to incidents.

The knowledge base determines **what resources are required**, the pathfinding component determines **how quickly responders can reach incidents**, and the CSP component determines **how those resources should be allocated**.

<!-- Monike: update the future-integration wording to reflect the already connected dispatch interface, once verified on the final branch. Distinguish scenario-based road closures from live traffic. Refer to Section 10.2 for shared limitations. -->

---

## 6. CSP and Dispatch Optimisation

**Contributor:** Lea Stanisavljevic ([@bytelea](https://github.com/bytelea))  
**Suggested length:** 700–900 words total

### 6.1 Overview and Design Justification

<!-- Describe the allocation problem and why constraint optimisation is appropriate. Link src/csp.py and src/dispatch.py. -->

### 6.2 Formal CSP Representation

#### Variables

<!-- Each inferred resource requirement/slot is a variable, rather than each incident being a single variable. Include an actual role identifier. -->

#### Domains

<!-- Eligible responders plus None; explain availability, capability, reachability and travel-time ordering. -->

#### Hard Constraints

<!-- Explain unique allocation and all eligibility constraints; distinguish a valid partial service outcome from an invalid assignment. -->

#### Optimisation Preferences

<!-- Explain priority and travel time preferences, and why unmet roles are permitted. -->

### 6.3 Knowledge Base and Ontology Integration

<!-- Explain how incident assessments, ontology inheritance and the responder-to-incident travel matrix build the CSP. Include a capability inheritance example. -->

### 6.4 Allocation Algorithms

#### Basic Backtracking

<!-- Describe recursive search, consistency checking, complete assignment scoring and selection of the best feasible solution. -->

#### Minimum Remaining Values (MRV)

<!-- Explain selection by remaining eligible responders, priority tie-break and why None is excluded from that count. -->

#### Forward Checking

<!-- Show how an assigned responder is removed from remaining domains. Explain why None means a domain does not become empty solely because eligible responders run out. -->

#### Greedy Baseline

<!-- Explain priority order, nearest eligible responder selection and absence of reconsideration. -->

### 6.5 Lexicographic Optimisation Objective

<!-- Define the ordered score (unmet Critical, High, Medium, Low requirements, priority-weighted travel time), the rank values and weighted sum. Lower lexicographic score is better. Distinguish requirement coverage from number of fully served incidents and hard response-time constraints. -->

### 6.6 Justification for CSP and Worked Allocation Example

<!-- Use the controlled competing-resources test: two equally prioritised BLS requirements, Ambulance 1 can reach both, Ambulance 2 can only reach Incident 1. Include the actual time matrix and explain why greedy fulfils 1/2 while CSP fulfils 2/2. Refer to Section 9.6 for measured evaluation. -->

### 6.7 Dispatch Interface and Explainability

<!-- Describe dispatch() inputs, algorithm options, assignment/incident/metric outputs, and actual example explanations. Do not claim unassigned explanations identify every rejected alternative. -->

### 6.8 Computational Complexity

<!-- Explain worst-case exponential search, exhaustive optimality under the defined objective, and heuristic overhead. Explain that MRV and forward checking do not automatically guarantee a faster runtime. Refer to Sections 9.6 and 10.3. -->

---

## 7. Simulation and Scenarios

**Contributor:** Nada Abassi ([@Nadaaa72](https://github.com/Nadaaa72))  
**Suggested length:** 350–500 words total

### 7.1 Simulation Environment and Data Representation

<!-- Explain the structure and validation of synthetic incidents, responders, scenario inputs and graph modifications. -->

### 7.2 Predefined Scenarios

| Scenario | Purpose |
| :--- | :--- |
| Normal | Establish baseline allocation under normal conditions. |
| Resource shortage | Examine competing demands when available resources are insufficient. |
| Specialist resources | Examine capability-specific requirements and limited specialist vehicles. |
| Road closure | Examine changed reachability or travel times after a simulated road closure. |

<!-- Expand briefly with actual inputs and intended test conditions for each scenario. Put measured outcomes in Section 9.7. -->

### 7.3 Random Scenario Generation

<!-- Describe generate_scenario(), its inputs, seed, incident/responder generation and limitations. -->

### 7.4 Reproducibility and Experimental Design

<!-- Explain how scenario inputs are controlled, how to reproduce a generated case and what comparison conditions are held constant. -->

### 7.5 Simulation Integration

<!-- Explain how simulation data is passed to the knowledge base, graph, travel matrix, dispatch and evaluation. -->

---

## 8. System Integration and Dashboard

**Contributor:** Hania Amear ([@HaniaAmear25](https://github.com/HaniaAmear25))  
**Suggested length:** 350–500 words total

### 8.1 Integration Design

<!-- Explain how the components are wired together and how data structures/interfaces are kept consistent. Identify actual entry point(s). -->

### 8.2 End-to-End System Execution

<!-- Describe the actual execution workflow and link the run instructions in README. Explain any handling of empty inputs, errors or unavailable resources that is implemented. -->

### 8.3 Dashboard and User Interaction

<!-- Describe the actual interface, scenario/algorithm selection and relevant outputs. Include a genuine screenshot after integration. Avoid lengthy descriptions of styling. -->

### 8.4 Decision Explanations and System Outputs

<!-- Show how the interface exposes priorities, inferred requirements, travel times, allocations, unmet requirements and explanations, as supported by the final implementation. -->

### 8.5 Complete Worked System Example

<!-- Use one real successful run. Show input facts -> fired rules -> priority and requirements -> travel matrix -> CSP eligibility and assignment -> final output. Include actual values and explain how all five contributions interact. Reference Sections 4.9 and 6.6 rather than copying them. -->

---

## 9. Evaluation and Testing

**Lead contributor:** Nada Abassi  
**Supporting contributors:** All team members  
**Suggested length:** 700–1,000 words total (excluding tables and charts)

### 9.1 Evaluation Objectives

<!-- Define the questions being tested: correctness of reasoning, routing and allocation; benefit of heuristics and CSP; behaviour under resource shortages; integration reliability. -->

### 9.2 Experimental Methodology

<!-- Record scenario names, sample sizes, random seeds, software/hardware environment where known, repeat counts, baseline algorithms, and commands. Compare algorithms on identical inputs. Distinguish repeated measurements from single runs. -->

### 9.3 Evaluation Metrics

<!-- Define each metric: route cost, nodes explored, runtime, assigned/unassigned requirements, priority-specific unmet requirements, fully served incidents, double bookings, target response times and lexicographic score. Weighted travel time alone is not a fair comparison when coverage differs. -->

### 9.4 Pathfinding Evaluation

**Contributor:** Monike Ozeias Santos

<!-- Reference the existing benchmark in Section 5.6. Summarise the main result and add any distinct scenario-level routing findings without repeating the original table. -->

### 9.5 Knowledge Representation and Reasoning Evaluation

**Contributor:** Richard Taiwo

<!-- Use expected vs actual priorities, requirement counts, conflict resolution, capability inheritance and proof/trace checks. Record actual test results including negative cases. -->

### 9.6 CSP and Dispatch Evaluation

**Contributor:** Lea Stanisavljevic

#### Allocation Correctness

<!-- Verify eligibility, reachability, unique allocation, priority handling and agreement with basic exhaustive backtracking. -->

#### CSP vs Greedy

<!-- Summarise the controlled example and compare actual objective scores. Refer to Section 9.7 for aggregate seeded results. Do not claim CSP always wins strictly. -->

#### Backtracking vs MRV and Forward Checking

<!-- Report the measured node counts and objective values. Separate the effects of individual heuristics only if experiments were actually performed. -->

#### Search Effort and Execution Time

<!-- Discuss node reductions, timing overhead and scalability. Include timings with methodology and units; avoid implying single runs are robust averages. -->

### 9.7 Scenario-Based Evaluation

**Contributor:** Nada Abassi

#### Predefined Scenario Results

<!-- Summarise actual results for normal, shortage, specialist and road closure scenarios. -->

#### Seeded Random Scenario Results

<!-- Report the actual number of generated cases and how often CSP is better, tied or worse than greedy under the full score. Include saved CSV/chart links where available. -->

#### Resource Shortages and Response Targets

<!-- Discuss unmet critical roles, capability shortages, target achievement and coverage. Capability supply counts can overlap because one vehicle may provide several capabilities but fill only one slot. -->

#### Road Closure Impact

<!-- Compare before/after routing and allocation results; distinguish changed travel times from changes in assignment. -->

### 9.8 End-to-End Integration Testing

**Contributor:** Hania Amear

<!-- Verify that the actual entry point runs and outputs match the underlying component results. Record real integration test cases and outcomes. -->

### 9.9 Automated Test Suite

**Contributors:** All team members

<!-- Use a table of test files, purpose and actual passed/failed counts from the final suite. Include the command python -m pytest -q. Do not add old full-suite counts together or describe unrun tests as passed. -->

### 9.10 Discussion and Interpretation of Results

**Contributors:** All team members (suggested coordinator: Nada)

<!-- Interpret results against the project objectives. Discuss when a simpler approach is sufficient, when CSP adds value, why fewer nodes may not mean lower runtime, and limits of the experimental evidence. -->

---

## 10. Limitations and Future Improvements

**Contributors:** All team members  
**Suggested length:** 250–400 words total

### 10.1 Knowledge Representation Limitations

**Contributor:** Richard Taiwo

<!-- Simplified domain rules, synthetic assumptions, knowledge completeness and any unsupported incident types. -->

### 10.2 Pathfinding Limitations

**Contributor:** Monike Ozeias Santos

<!-- Summarise or reference Section 5.8; small graph, estimated weights, heuristic assumptions and no live traffic. -->

### 10.3 CSP Scalability and Optimisation Limitations

**Contributor:** Lea Stanisavljevic

<!-- Exhaustive search, None domain values, static dispatch snapshot, individual requirement objective and absence of hard response-time limits. Avoid repeating Section 6.8. -->

### 10.4 Simulation and Data Limitations

**Contributor:** Nada Abassi

<!-- Synthetic inputs, representativeness of scenarios, seeds and limited empirical validation. -->

### 10.5 Integration Limitations

**Contributor:** Hania Amear

<!-- Describe genuine limitations of the final integrated application and interface. -->

### 10.6 Future Improvements

<!-- Identify a small number of realistic extensions beyond the MVP, tied to limitations and experimental evidence. Clearly label them as future work. -->

---

## 11. Conclusion

**Contributors:** All team members (suggested coordinator: Lea)  
**Suggested length:** 150–250 words total

<!-- Summarise what was actually achieved, how knowledge-driven AI components work together, key verified findings and whether the revised MVP was met. Do not introduce new results or promise unimplemented features. -->

---

## 12. Individual Contributions

**Contributors:** All team members  
**Suggested length:** 100–150 words total, approximately 20–30 words per member

| Team Member | Primary Responsibility | Completed Contributions |
| :--- | :--- | :--- |
| Lea Stanisavljevic | CSP & Dispatch Optimisation | To be completed by Lea |
| Monike Ozeias Santos | Pathfinding & Search | To be completed by Monike |
| Richard Taiwo | Knowledge Representation & Reasoning | To be completed by Richard |
| Nada Abassi | Simulation & Evaluation | To be completed by Nada |
| Hania Amear | Dashboard & System Integration | To be completed by Hania |

<!-- State actual completed work, important source/test files and integration contributions. Keep the contribution statement consistent with README. The individual 500–750 word reflection is a separate submission, not this section. -->

---

## 13. References

**Contributors:** All team members  
**Suggested length:** No word target; include only relevant sources actually used.

<!-- Use one consistent academic reference style. Cite the module lectures/labs, AIMA textbook, relevant algorithm literature and software documentation where used. Link sources and acknowledge any adapted code, data or diagrams. Verify bibliographic details. -->

---

## 14. Academic Integrity and AI Acknowledgement

**Contributors:** All team members  
**Suggested length:** 100–150 words total (expand if needed for accurate disclosure)

<!-- Each member should identify the AI tools actually used and what they assisted with. Do not assume everyone used the same tools. Acknowledge external sources appropriately. -->

| Team Member | AI Tools Used (if any) | Nature of Assistance |
| :--- | :--- | :--- |
| Lea Stanisavljevic | To be completed | To be completed |
| Monike Ozeias Santos | To be completed | To be completed |
| Richard Taiwo | To be completed | To be completed |
| Nada Abassi | To be completed | To be completed |
| Hania Amear | To be completed | To be completed |

<!-- Confirm that each member has reviewed and understands their work. All students remain responsible for their code, written material, design decisions and explanations during the demonstration. Remove draft prompts and placeholders once complete. -->
