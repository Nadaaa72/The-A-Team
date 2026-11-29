import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from html import escape
from math import isfinite

from src.integration import run_pipeline
from src.dispatch import dispatch
from src.simulation import list_scenarios, load_scenario
from src.sample_network import create_sample_network
from src.pathfinding import astar, dijkstra


# Page configuration
st.set_page_config(
    page_title="Emergency Response AI",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
    .stApp {
        background-color: #0f172a;
        color: #e2e8f0;
    }

    html, body, .stApp, .stMarkdown, .stButton button {
        font-family: 'Segoe UI', Arial, sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Segoe UI', Arial, sans-serif !important;
        color: #f1f5f9 !important;
        font-weight: 600 !important;
    }

    h1 {
        font-size: 2.1rem !important;
        letter-spacing: -0.5px;
    }

    h2, h3 {
        font-size: 1.35rem !important;
    }

    [data-testid="stSidebar"] {
        background-color: #162033;
    }

    [data-testid="stHeader"] {
        background-color: #0f172a;
    }

    [data-testid="stMetric"] {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 18px;
    }

    [data-testid="stMetricValue"] {
        color: #f8fafc;
        font-weight: 600;
    }

    [data-testid="stMetricLabel"] {
        color: #cbd5e1;
    }

    .stButton button[kind="primary"] {
        background-color: #2563eb;
        color: white;
        border: none;
        border-radius: 7px;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
    }

    .stTabs [data-baseweb="tab"] {
        color: #cbd5e1 !important;
        font-size: 16px;
        font-weight: 600;
        padding: 12px 20px;
    }

    .stTabs [aria-selected="true"] {
        color: #60a5fa !important;
    }

    [data-testid="stExpander"] {
        background-color: #1e293b;
        border-radius: 8px;
    }

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }
    
    [data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"] {
        display: none;
    }
</style>
""", unsafe_allow_html=True)

st.title("Emergency Response AI")
st.caption("Incident assessment, routing and resource allocation")


# Helper functions
def format_name(name):
    return name.replace("_", " ").title()


capability_names = {
    "bls": "Basic Life Support (BLS)",
    "als": "Advanced Life Support (ALS)",
    "fire_suppression": "Fire Suppression",
    "rescue_tools": "Rescue Equipment",
    "aerial": "Aerial Ladder",
    "hazmat": "Hazardous Materials Response"
}


def format_capability(capability):
    return capability_names.get(
        capability,
        format_name(capability)
    )

def format_fact(fact):
    fact = str(fact)

    if "(" not in fact or not fact.endswith(")"):
        return fact.replace("_", " ")

    predicate, arguments = fact.split("(", 1)

    values = [
        value.strip()
        for value in arguments[:-1].split(",")
    ]

    labels = {
        "incident_type": "Emergency type",
        "casualties": "Casualties",
        "trapped": "People trapped",
        "vehicles_involved": "Vehicles involved",
        "symptom": "Reported symptom",
        "hazard": "Hazard",
        "building": "Building type",
        "fire_size": "Fire size",
        "occupied": "Building occupied",
        "priority": "Priority",
        "target_response": "Response target"
    }

    label = labels.get(
        predicate,
        predicate.replace("_", " ").capitalize()
    )

    if len(values) > 1:
        detail = ", ".join(values[1:])
        detail = detail.replace("_", " ")

        return f"{label}: {detail}"

    return f"{label}: {values[0]}"


with st.container(border=True):

    st.subheader("Simulation Settings")

    scenarios = list_scenarios()

    col1, col2, col3 = st.columns(3)

    with col1:
        scenario = st.selectbox(
            "Emergency Scenario",
            scenarios,
            index=scenarios.index("normal")
            if "normal" in scenarios else 0,
            format_func=format_name
        )

    with col2:
        routing_algorithm = st.selectbox(
            "Routing Algorithm",
            ["astar", "dijkstra"],
            format_func=lambda name:
                "A*" if name == "astar" else "Dijkstra"
        )

    with col3:
        dispatch_algorithm = st.selectbox(
            "Dispatch Algorithm",
            ["csp", "backtracking", "greedy"],
            format_func=lambda name:
                "CSP" if name == "csp" else name.title()
        )

    run_simulation = st.button(
        "Run Simulation",
        type="primary",
        use_container_width=True
    )


# Run the integrated AI system
if run_simulation:
    with st.spinner("Running AI simulation..."):

        st.session_state["results"] = run_pipeline(
            scenario_name=scenario,
            routing_algorithm=routing_algorithm,
            dispatch_algorithm=dispatch_algorithm
        )

        # Remove comparison results from previous simulation
        st.session_state.pop("selected_route", None)
        st.session_state.pop("comparison", None)
        st.session_state.pop("comparison_assignments", None)


# Wait for simulation
if "results" not in st.session_state:
    st.info("Select a scenario and click Run Simulation.")
    st.stop()


# Retrieve simulation results
results = st.session_state["results"]

metrics = results["dispatch"]["metrics"]
assignments = results["dispatch"]["assignments"]


# Simulation overview
st.subheader("Simulation Overview")

st.caption(
    f"Scenario: {format_name(results['scenario_name'])} | "
    f"Routing: {results['routing_algorithm'].upper()} | "
    f"Dispatch: {results['dispatch_algorithm'].upper()}"
)

total = metrics["total_requirements"]
assigned = metrics["assigned_requirements"]
unassigned = metrics["unassigned_requirements"]

coverage = (assigned / total * 100) if total else 100

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Active Incidents",
    len(results["incidents"])
)

col2.metric(
    "Resource Coverage",
    f"{coverage:.1f}%"
)

col3.metric(
    "Assigned Travel Time",
    f"{metrics['total_travel_time']} min"
)

col4.metric(
    "Unmet Requirements",
    unassigned
)



if unassigned > 0:
    st.warning(
        f"{assigned} of {total} resource requirements fulfilled. "
        f"{unassigned} remain unassigned."
    )
else:
    st.success(
        f"All {total} resource requirements fulfilled."
    )

st.caption(
    "Travel time is the combined travel time of assigned responders. "
    "Resource coverage does not guarantee response targets are met."
)

st.divider()


# Main dashboard tabs
dispatch_tab, reasoning_tab, routing_tab, comparison_tab = st.tabs([
    "Dispatch",
    "Reasoning",
    "Routing",
    "Comparison"
])


# --------------------------------------------------
# TAB 1: DISPATCH
# --------------------------------------------------

with dispatch_tab:

    st.subheader("Incident Overview")
    assessment_data = {
        a.to_dict()["incident_id"]: a.to_dict()
        for a in results["assessments"]
    }
    incident_rows = []
    for incident_id, data in assessment_data.items():
        roles = [a for a in assignments if a["incident_id"] == incident_id]
        covered = sum(a["status"] == "assigned" for a in roles)
        required = len(data["requirements"])
        incident_rows.append({
            "Incident": incident_id,
            "Location": results["incidents"][incident_id]["location"].split(" - ", 1)[-1],
            "Type": format_name(data["type"]),
            "Priority": data["priority"],
            "Resources": f"{covered}/{required}",
            "Status": "Fully covered" if covered == required else "Partial" if covered else "Unserved"
        })
        # Visual incident cards
    priority_colours = {
        "critical": "#f87171",
        "high": "#fbbf24",
        "medium": "#60a5fa",
        "low": "#4ade80"
    }

    for incident in incident_rows:

        incident_id = incident["Incident"]

        roles = [
            a for a in assignments
            if a["incident_id"] == incident_id
        ]

        required = len(
            assessment_data[incident_id]["requirements"]
        )

        covered = sum(
            a["status"] == "assigned" for a in roles
        )

        progress = covered / required if required else 1

        priority_colour = priority_colours.get(
            incident["Priority"].lower(),
            "#cbd5e1"
        )

        status_colour = (
            "#4ade80" if covered == required
            else "#fbbf24" if covered
            else "#f87171"
        )

        with st.container(border=True):

            left, right = st.columns([3, 1])

            with left:
                st.markdown(f"### {incident_id}")

                st.write(
                    f"{incident['Type']} | "
                    f"{incident['Location']}"
                )

            with right:
                st.markdown(
                    f"<span style='color:{priority_colour};"
                    f"font-weight:600;'>"
                    f"{escape(incident['Priority'])} priority"
                    f"</span>",
                    unsafe_allow_html=True
                )

            st.markdown(
                f"<span style='color:{status_colour};"
                f"font-weight:600;'>"
                f"{escape(incident['Status'])}</span>"
                f" | {covered} of {required} resources",
                unsafe_allow_html=True
            )

            st.progress(progress)

            for role in roles:

                capability = format_capability(
                    role["capability"]
                )

                if role["status"] == "assigned":

                    st.write(
                        f"✓ {role['responder_id']} | "
                        f"{capability} | "
                        f"{role['travel_time']} min"
                    )

                else:
                    st.markdown(
                        f":red[Unassigned: {capability}]"
                    )

    with st.expander("View incident table"):
        st.dataframe(
            pd.DataFrame(incident_rows),
            hide_index=True,
            use_container_width=True
        )

    st.subheader("Detailed Resource Allocation")

    

    assignment_df = pd.DataFrame(assignments)

    if not assignment_df.empty:

        display_df = assignment_df[
            [
                "incident_id",
                "priority",
                "capability",
                "responder_id",
                "travel_time",
                "status"
            ]
        ].copy()

        display_df["capability"] = (
            display_df["capability"].map(format_capability)
        )

        display_df["responder_id"] = (
            display_df["responder_id"].fillna("Unassigned")
        )

        display_df = display_df.rename(columns={
            "incident_id": "Incident",
            "priority": "Priority",
            "capability": "Required Capability",
            "responder_id": "Assigned Responder",
            "travel_time": "Travel Time (min)",
            "status": "Status"
        })

        display_df["Response Target (min)"] = [
            assessment_data[a["incident_id"]]["target_response_minutes"]
            for a in assignments
        ]
        target_status = []
        for a in assignments:
            target = assessment_data[a["incident_id"]]["target_response_minutes"]
            if a["status"] != "assigned":
                target_status.append("Unassigned")
            elif a["travel_time"] <= target:
                target_status.append("Met")
            else:
                target_status.append("Missed")
        display_df["Target Status"] = target_status

        st.dataframe(
            display_df,
            hide_index=True,
            use_container_width=True
        )

        st.subheader("Response Time Performance")
        met = target_status.count("Met")
        missed = target_status.count("Missed")
        c1, c2, c3 = st.columns(3)
        c1.metric("Assigned roles within target", met)
        c2.metric("Assigned roles missing target", missed)
        c3.metric("Unassigned roles", target_status.count("Unassigned"))
        if missed:
            st.warning(f"{missed} assigned resource(s) exceed their incident response target.")
        st.caption("Targets are simulated knowledge-base recommendations, not real emergency service standards. Each row is one resource requirement; unassigned roles are counted separately.")

        # Detailed explanations are optional
        with st.expander("View Dispatch Explanations"):

            for assignment in assignments:

                responder = (
                    assignment.get("responder_id")
                    or "Unassigned"
                )

                st.markdown(
                    f"**{assignment['incident_id']} — "
                    f"{format_capability(assignment['capability'])}**"
                )

                st.write(f"Responder: {responder}")

                st.write(
                    assignment.get(
                        "explanation",
                        "No explanation available."
                    )
                )

                st.divider()

    else:
        st.info("No resource assignments required.")


# --------------------------------------------------
# TAB 2: KNOWLEDGE REPRESENTATION AND REASONING
# --------------------------------------------------

with reasoning_tab:

    st.subheader("Incident Assessment")

    st.caption(
        "How the knowledge base determines priorities "
        "and required resources."
    )

    priority_colours = {
        "critical": "#f87171",
        "high": "#fbbf24",
        "medium": "#60a5fa",
        "low": "#4ade80"
    }

    for assessment in results["assessments"]:

        data = assessment.to_dict()
        rounds = data["forward_chaining_rounds"]

        colour = priority_colours.get(
            data["priority"].lower(),
            "#cbd5e1"
        )

        with st.expander(
            f"{data['incident_id']} | "
            f"{format_name(data['type'])} | "
            f"{data['priority']} Priority"
        ):

            st.markdown(
                f"<span style='color:{colour};"
                f"font-size:22px;font-weight:600;'>"
                f"{escape(data['priority'])} priority"
                f"</span>",
                unsafe_allow_html=True
            )

            c1, c2 = st.columns(2)

            c1.metric(
                "Response target",
                f"{data['target_response_minutes']} min"
            )

            c2.metric(
                "Resources required",
                len(data["requirements"])
            )

            capabilities = [
                format_capability(req["capability"])
                for req in data["requirements"]
            ]

            st.markdown("**Required capabilities**")
            st.write(" | ".join(capabilities))

            st.divider()

            st.markdown("**Reasoning process**")

            # Initial facts
            with st.container(border=True):

                st.markdown("**1. Initial facts**")

                if rounds:
                    columns = st.columns(2)

                    for i, fact in enumerate(rounds[0]):
                        with columns[i % 2]:
                            st.write(format_fact(fact))

            st.markdown(
                "<div style='text-align:center;"
                "color:#60a5fa;font-size:20px;'>↓</div>",
                unsafe_allow_html=True
            )

            # Forward chaining
            with st.container(border=True):

                st.markdown("**2. Forward chaining**")

                st.write(
                    f"{max(0, len(rounds) - 1)} inference rounds | "
                    f"{len(data['rules_fired'])} rules fired"
                )

                st.caption(
                    "Rules are applied to derive new facts."
                )

            st.markdown(
                "<div style='text-align:center;"
                "color:#60a5fa;font-size:20px;'>↓</div>",
                unsafe_allow_html=True
            )

            # Final outcome
            with st.container(border=True):

                st.markdown("**3. Assessment outcome**")

                st.markdown(
                    f"<span style='color:{colour};"
                    f"font-weight:600;'>"
                    f"{escape(data['priority'])} priority"
                    f"</span>",
                    unsafe_allow_html=True
                )

            # Detailed inference rounds
            with st.expander("View inference rounds"):

                for number, facts in enumerate(rounds[1:], 1):

                    st.markdown(f"**Round {number}**")

                    for fact in facts:
                        st.write(f"• {format_fact(fact)}")

            # Applied rules
            with st.expander("View applied rules"):

                st.dataframe(
                    pd.DataFrame({
                        "Rule": data["rules_fired"]
                    }),
                    hide_index=True,
                    use_container_width=True
                )

            # Original technical evidence
            with st.expander("View technical details"):

                st.text(
                    data["explanation"].replace(
                        "Incident Incident",
                        "Incident",
                        1
                    )
                )

                rows = []

                for number, facts in enumerate(rounds):

                    stage = (
                        "Initial Facts"
                        if number == 0
                        else f"Round {number}"
                    )

                    for fact in facts:
                        rows.append({
                            "Stage": stage,
                            "Fact": fact
                        })

                st.dataframe(
                    pd.DataFrame(rows),
                    hide_index=True,
                    use_container_width=True,
                    height=350
                )


# --------------------------------------------------
# TAB 3: SEARCH AND ROUTING
# --------------------------------------------------

with routing_tab:

    st.subheader("Road Network and Assigned Routes")
    graph = results["graph"]
    base_graph = create_sample_network()
    positions = graph.coordinates
    allocated = [a for a in assignments if a["status"] == "assigned"]
    selected = st.selectbox(
        "Highlight an assigned route",
        list(range(len(allocated))) if allocated else [None],
        format_func=lambda i: (
            f"{allocated[i]['responder_id']} → {allocated[i]['incident_id']} ({format_capability(allocated[i]['capability'])})"
            if i is not None else "No assigned routes"
        ),
        key="selected_route"
    )
    road_map = folium.Map(location=[53.3498, -6.2603], zoom_start=13, tiles="OpenStreetMap")
    roads = folium.FeatureGroup(name="Simulated roads").add_to(road_map)
    closures = folium.FeatureGroup(name="Closed roads").add_to(road_map)
    routes = folium.FeatureGroup(name="Selected route").add_to(road_map)
    markers = folium.FeatureGroup(name="Locations").add_to(road_map)
    seen = set()
    for start, neighbours in base_graph.adjacency.items():
        for end, weight in neighbours.items():
            edge = frozenset((start, end))
            if edge in seen:
                continue
            seen.add(edge)
            closed = end not in graph.adjacency[start]
            folium.PolyLine(
                [positions[start], positions[end]],
                color="#c62828" if closed else "#64748b",
                weight=4 if closed else 3,
                opacity=0.85,
                dash_array="8 6" if closed else None,
                tooltip=f"{start} — {end}: " + ("Closed" if closed else f"{graph.adjacency[start][end]} min")
            ).add_to(closures if closed else roads)

    if selected is not None:
        a = allocated[selected]
        start = results["responders"][a["responder_id"]]["location"]
        end = results["incidents"][a["incident_id"]]["location"]
        search = astar if results["routing_algorithm"] == "astar" else dijkstra
        route = search(graph, start, end)
        if route["path"]:
            folium.PolyLine(
                [positions[node] for node in route["path"]],
                color="#2563eb", weight=7, opacity=0.95,
                tooltip=f"{a['responder_id']} → {a['incident_id']}: {route['total_time']} min"
            ).add_to(routes)
            st.write(f"**Selected route:** {' → '.join(route['path'])} | **{route['total_time']} min**")
        else:
            st.warning("No reachable route found.")

    assessment_by_id = {a.to_dict()["incident_id"]: a.to_dict() for a in results["assessments"]}
    for node, coords in positions.items():
        incident_details = []
        responder_details = []
        for incident_id, incident in results["incidents"].items():
            if incident["location"] == node:
                assessment = assessment_by_id[incident_id]
                incident_details.append(f"{escape(incident_id)}: {escape(str(assessment['type']))} | {escape(str(assessment['priority']))} | Target: {assessment['target_response_minutes']} min")
        for responder_id, responder in results["responders"].items():
            if responder["location"] == node:
                availability = "Available" if responder["available"] else "Unavailable"
                responder_details.append(f"{escape(responder_id)}: {escape(format_name(responder['vehicle_class']))} | {availability}")
        details = incident_details + responder_details
        popup = "<br>".join([f"<b>{escape(node)}</b>"] + details)
        if details:
            folium.Marker(coords, tooltip=node, popup=folium.Popup(popup, max_width=350),
                          icon=folium.Icon(color="red" if incident_details else "blue", icon="info-sign")).add_to(markers)
        else:
            folium.CircleMarker(coords, radius=4, color="#64748b", fill=True, tooltip=node).add_to(markers)
    folium.LayerControl().add_to(road_map)
    # Keep the initial viewport centred on the Dublin road network.
    st_folium(
        road_map,
        height=500,
        use_container_width=True,
        returned_objects=[],
        center=[53.3498, -6.2700],
        zoom=13,
        key=f"road_network_map_{results['scenario_name']}"
    )
    st.caption("Red markers: incidents | Blue markers: responder locations | Blue line: selected route | Dashed red line: closed road | Grey lines: simulated roads")
    st.caption("OpenStreetMap background with simplified simulated graph edges and travel times. Lines connect graph nodes and do not represent verified real-world driving routes. Map tiles require internet access.")

    st.subheader("Travel Time Matrix")

    routing_name = (
        "A*"
        if results["routing_algorithm"] == "astar"
        else "Dijkstra"
    )

    st.caption(
        f"Travel times calculated using {routing_name}. "
        "Each row represents a responder and each column "
        "represents an emergency incident."
    )

    travel_df = pd.DataFrame.from_dict(
        results["travel_times"],
        orient="index"
    )

    travel_df.index.name = "Responder"

    # Display unreachable routes clearly
    travel_df = travel_df.apply(lambda col: col.map(lambda value: f"{value:g}" if isfinite(value) else "Unreachable"))

    st.dataframe(
        travel_df,
        use_container_width=True
    )

    st.caption(
        "All travel times are measured in minutes. "
        "Unreachable indicates that no valid route exists."
    )


# --------------------------------------------------
# TAB 4: ALGORITHM COMPARISON
# --------------------------------------------------

with comparison_tab:

    st.subheader("Dispatch Algorithm Comparison")

    st.caption(
        "Compare CSP, basic backtracking and greedy allocation "
        "using identical incidents, responders and travel times."
    )

    if st.button("Compare Algorithms", type="primary"):

        comparison = []
        comparison_assignments = {}

        for algorithm in ["csp", "backtracking", "greedy"]:

            output = dispatch(
                results["assessments"],
                results["responders"],
                results["travel_times"],
                algorithm=algorithm
            )

            m = output["metrics"]

            total_required = m["total_requirements"]

            algorithm_coverage = (
                m["assigned_requirements"] / total_required * 100
                if total_required
                else 100
            )

            comparison.append({
                "Algorithm": algorithm.upper(),
                "Assigned": m["assigned_requirements"],
                "Unassigned": m["unassigned_requirements"],
                "Coverage (%)": round(algorithm_coverage, 1),
                "Travel Time (min)": m["total_travel_time"],
                "Weighted Travel Time": m["weighted_travel_time"],
                "Optimisation Score": str(m.get("score", "N/A")),
                "Nodes Explored": m["nodes_explored"],
                "Execution Time (ms)": round(
                    m["execution_time"] * 1000, 4
                )
            })

            comparison_assignments[algorithm] = (
                output["assignments"]
            )

        st.session_state["comparison"] = pd.DataFrame(
            comparison
        )

        st.session_state["comparison_assignments"] = (
            comparison_assignments
        )

    if "comparison" in st.session_state:

        comparison_df = st.session_state["comparison"]

        st.dataframe(
            comparison_df,
            hide_index=True,
            use_container_width=True
        )

        st.markdown("#### Resource Allocation Comparison")

        st.bar_chart(
            comparison_df.set_index("Algorithm")[
                ["Assigned", "Unassigned"]
            ],
            color=["#2E9E65", "#D9534F"],
            horizontal=True,
            stack=True
        )

        st.caption(
            "Green represents fulfilled requirements. "
            "Red represents unmet requirements."
        )

        st.caption(
            "Nodes explored is not applicable to greedy allocation. "
            "Execution times may vary between runs."
        )

        # Show exact assignments for each algorithm
        with st.expander("View Individual Algorithm Assignments"):

            for algorithm, algorithm_assignments in (
                st.session_state["comparison_assignments"].items()
            ):

                st.markdown(f"**{algorithm.upper()}**")

                algorithm_df = pd.DataFrame(
                    algorithm_assignments
                )

                if not algorithm_df.empty:

                    st.dataframe(
                        algorithm_df[
                            [
                                "incident_id",
                                "capability",
                                "responder_id",
                                "travel_time",
                                "status"
                            ]
                        ].rename(columns={
                            "incident_id": "Incident",
                            "capability": "Capability",
                            "responder_id": "Responder",
                            "travel_time": "Travel Time (min)",
                            "status": "Status"
                        }),
                        hide_index=True,
                        use_container_width=True
                    )

    else:
        st.info(
            "Click Compare Algorithms to evaluate "
            "the three dispatch approaches."
        )
