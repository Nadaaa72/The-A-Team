# Emergency Response AI Command Centre

## Dublin Emergency Response AI System

**Module:** AINL3001 - Knowledg-Driven Artificial Intelligence  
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
8. [Dashboard and System Integration](#8-dashboard-and-system-integration)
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

<!-- Describe the emergency response problem and why coordinated dispatch is important. -->

### 1.2 Project Aim and Objectives

<!-- Explain what the system is intended to achieve. -->

### 1.3 Project Scope and Minimum Viable Product

<!-- Define the final scope, assumptions and educational simulation context. -->

### 1.4 Knowledge-Driven AI Approach

<!-- Explain why symbolic reasoning, search and CSP were selected. -->

---

## 2. AI Problem Formulation

**Contributors:** All team members

### 2.1 Problem Definition

### 2.2 State Representation

### 2.3 Initial State

### 2.4 Actions and Transition Model

### 2.5 Goal Conditions

### 2.6 Constraints and Assumptions

### 2.7 Optimisation Objectives

<!-- Follow the AIMA-inspired problem formulation specified in the assignment brief. -->

---

## 3. System Architecture

**Lead contributor:** Hania Amear  
**Supporting contributors:** All team members

### 3.1 Architecture Overview

<!-- Insert the overall system architecture diagram. -->

### 3.2 System Components

### 3.3 Data Flow

### 3.4 Component Dependencies and Interfaces

### 3.5 Technologies and Repository Structure

---

## 4. Knowledge Representation and Reasoning

**Contributor:** Richard Taiwo ([@richytaiwo](https://github.com/richytaiwo))

### 4.1 Overview

### 4.2 Knowledge Representation

### 4.3 Ontology and Knowledge Graph

### 4.4 Knowledge Base and Facts

### 4.5 Inference Rules

### 4.6 Reasoning Mechanism

### 4.7 Incident Classification and Priority Assessment

### 4.8 Resource Requirements and Capability Inheritance

### 4.9 Reasoning Examples and Explainability

### 4.10 Integration with Dispatch Optimisation

<!-- Richard: adjust or extend these subsections to reflect the implemented knowledge representation and reasoning techniques. -->

---

## 5. Pathfinding and Search

**Contributor:** Monike Ozeias Santos ([@monikeoz](https://github.com/monikeoz))

### 5.1 Overview

The Pathfinding and Search component is responsible for calculating efficient routes between emergency responders and incident locations. It uses a weighted road graph to represent the simulated road network, where locations are represented as nodes and roads are represented as edges. Each edge has an estimated travel time in minutes.

Two shortest-path algorithms were implemented: Dijkstra's algorithm and A* search. Dijkstra's algorithm provides a baseline for finding the shortest route, while A* uses a heuristic to guide the search towards the destination. Both algorithms return the selected route, total estimated travel time, number of nodes explored, and execution time.

### 5.2 Road Network Representation

The road network was implemented in `src/graph.py` using a weighted graph data structure. The `RoadGraph` class stores locations in an adjacency dictionary, with each location connected to its neighbouring locations and the corresponding travel time.

Each location can also store geographical coordinates (latitude and longitude). These coordinates are used by the A* algorithm to calculate the estimated straight-line distance between locations.

The graph supports bidirectional roads, meaning that a connection can be travelled in both directions. Travel times are stored as edge weights, allowing the pathfinding algorithms to compare alternative routes and identify the route with the lowest total estimated travel time.

A sample network was created in `src/sample_network.py` to test the system. It contains seven locations, including emergency service bases, hospitals and incident locations, connected by ten bidirectional roads. The network uses simulated locations and estimated travel times rather than live road or traffic data.

### 5.3 Dijkstra's Algorithm

Dijkstra's algorithm was implemented in `src/pathfinding.py`. It calculates the shortest path between a starting location and a destination by repeatedly selecting the unvisited node with the lowest known travel cost.

The algorithm maintains the shortest known distance to each node and updates these distances when a cheaper route is discovered through a neighbouring node. Once the destination is reached, the route is reconstructed using the recorded predecessor nodes.

Dijkstra's algorithm was used as the baseline for evaluating the performance of A*. It guarantees an optimal shortest path when all edge weights are non-negative, which is the case in the implemented road network.

### 5.4 A* Search Algorithm

A* search was also implemented in `src/pathfinding.py`. It uses the same weighted road graph as Dijkstra's algorithm but introduces a heuristic to guide the search towards the destination.

The heuristic estimates the remaining travel time using the Haversine formula, which calculates the straight-line geographical distance between two coordinates on the Earth's surface. This distance is converted into an estimated travel time using an assumed maximum speed of 60 km/h.

The algorithm combines the known travel cost from the starting location with the estimated remaining cost to prioritise which node to explore next. This helps guide the search towards promising routes rather than exploring every possible direction.

The heuristic assumes that 60 km/h is an upper bound on the average speed represented by the simulated road connections. This assumption is important for maintaining the optimality of the search.

### 5.5 Travel Time Matrix

The travel time matrix was implemented in `src/travel_matrix.py`. Its purpose is to calculate the estimated travel time from each emergency responder to each incident.

The function `calculate_travel_matrix()` accepts a road graph, a dictionary of responders, a dictionary of incidents, and the selected pathfinding algorithm. It supports both A* and Dijkstra's algorithms.

The output is a nested dictionary containing the estimated travel time for every responder and incident combination. This allows the system to compare how quickly different emergency responders can reach different incidents.

If a destination cannot be reached, its travel time is represented as infinity. This makes unreachable routes distinguishable from valid routes.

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

### 5.8 Limitations and Future Improvements

The current implementation uses a small simulated road network with estimated travel times. It does not currently use live traffic information, real road data or changing traffic conditions.

Future improvements could include integrating real road network data, incorporating live traffic conditions into edge weights, and expanding the network to include more locations and emergency responders.

The pathfinding component is also intended to work alongside the team's responder allocation component. Further integration will allow the calculated travel time matrix to support the allocation of emergency responders to incidents.

The knowledge base determines **what resources are required**, the pathfinding component determines **how quickly responders can reach incidents**, and the CSP component determines **how those resources should be allocated**.

---

## 6. CSP and Dispatch Optimisation

**Contributor:** Lea Stanisavljevic ([@bytelea](https://github.com/bytelea))

### 6.1 Overview

### 6.2 CSP Problem Formulation

#### Variables

#### Domains

#### Constraints

### 6.3 Knowledge Base and Ontology Integration

### 6.4 Allocation Algorithms

#### Basic Backtracking

#### Minimum Remaining Values (MRV)

#### Forward Checking

#### Greedy Allocation

### 6.5 Priority-Aware Optimisation

### 6.6 Justification for Using CSP

### 6.7 Dispatch Interface and Explainability

### 6.8 Allocation Example

<!-- Lea: document the implemented CSP techniques, objective function, integration and controlled competing-resources example. -->

---

## 7. Simulation and Scenarios

**Contributor:** Nada Abassi ([@Nadaaa72](https://github.com/Nadaaa72))

### 7.1 Overview

### 7.2 Simulation Environment

### 7.3 Incident and Responder Representation

### 7.4 Predefined Scenarios

#### Normal Scenario

#### Resource Shortage Scenario

#### Specialist Resource Scenario

#### Road Closure Scenario

### 7.5 Random Scenario Generation

### 7.6 Reproducibility

### 7.7 Integration with Reasoning, Routing and Dispatch

<!-- Nada: document the simulation environment, predefined scenarios, random generation and reproducibility. -->

---

## 8. Dashboard and System Integration

**Contributor:** Hania Amear ([@HaniaAmear25](https://github.com/HaniaAmear25))

### 8.1 Overview

### 8.2 Dashboard Design

### 8.3 User Interaction and Scenario Selection

### 8.4 Incident and Responder Visualisation

### 8.5 Dispatch Results and Decision Explanations

### 8.6 Component Integration

### 8.7 End-to-End System Workflow

### 8.8 Example System Outputs

<!-- Hania: include screenshots and examples of the final integrated system. -->

---

## 9. Evaluation and Testing

**Lead contributor:** Nada Abassi  
**Supporting contributors:** All team members

### 9.1 Evaluation Objectives

### 9.2 Experimental Methodology

### 9.3 Evaluation Metrics

### 9.4 Pathfinding Evaluation

**Contributor:** Monike Ozeias Santos

<!-- Summarise the A* and Dijkstra comparison. Refer to Section 5.6 for detailed results. -->

### 9.5 Knowledge Representation and Reasoning Evaluation

**Contributor:** Richard Taiwo

<!-- Evaluate inferred priorities, resource requirements, reasoning correctness and explanations. -->

### 9.6 CSP and Dispatch Evaluation

**Contributor:** Lea Stanisavljevic

#### CSP vs Basic Backtracking

#### CSP vs Greedy Allocation

#### Resource Allocation Quality

#### Search Efficiency and Execution Time

#### Performance Across Simulation Scenarios

<!-- Include experimental results, comparison tables and interpretation. -->

### 9.7 Scenario-Based Evaluation

**Contributor:** Nada Abassi

<!-- Discuss resource shortages, specialist requirements, road closures and generated scenarios. -->

### 9.8 System Integration Testing

**Contributor:** Hania Amear

<!-- Document end-to-end testing and successful component integration. -->

### 9.9 Automated Testing

**Contributors:** All team members

<!-- Summarise the final automated test suite and results. -->

### 9.10 Discussion of Results

**Contributors:** All team members

<!-- Discuss the main findings, trade-offs and whether the system achieved its objectives. -->

---

## 10. Limitations and Future Improvements

**Contributors:** All team members

### 10.1 Knowledge Representation Limitations

**Contributor:** Richard Taiwo

### 10.2 Pathfinding Limitations

**Contributor:** Monike Ozeias Santos

### 10.3 CSP and Optimisation Limitations

**Contributor:** Lea Stanisavljevic

### 10.4 Simulation Limitations

**Contributor:** Nada Abassi

### 10.5 Dashboard and Integration Limitations

**Contributor:** Hania Amear

### 10.6 Future Improvements

<!-- Discuss realistic extensions beyond the current minimum viable product. -->

---

## 11. Conclusion

**Contributors:** All team members

<!-- Summarise the final implementation, achieved objectives, key findings and application of knowledge-driven AI techniques. -->

---

## 12. Individual Contributions

| Team Member | Primary Responsibility | Completed Contributions |
| :--- | :--- | :--- |
| Lea Stanisavljevic | CSP & Dispatch Optimisation | To be completed |
| Monike Ozeias Santos | Pathfinding & Search | To be completed |
| Richard Taiwo | Knowledge Representation & Reasoning | To be completed |
| Nada Abassi | Simulation & Evaluation | To be completed |
| Hania Amear | Dashboard & System Integration | To be completed |

<!-- Each team member should provide an accurate summary of their completed contributions. -->

---

## 13. References

<!-- Add academic references, lecture materials, textbooks and external resources used during development. -->

---

## 14. Academic Integrity and AI Acknowledgement

<!-- Accurately acknowledge the use of generative AI tools and other external assistance in accordance with the assignment specification. -->

<!-- Each team member remains responsible for understanding and explaining their submitted implementation, documentation and design decisions. -->
