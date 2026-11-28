import streamlit as st
import pandas as pd

from src.integration import run_pipeline
from src.dispatch import dispatch


# Page configuration
st.set_page_config(
    page_title="Emergency Response AI",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 Emergency Response AI Command Centre")

st.caption(
    "Knowledge-driven emergency assessment, "
    "intelligent routing and resource allocation."
)


# Sidebar controls
st.sidebar.header("Simulation Controls")

scenario = st.sidebar.selectbox(
    "Emergency Scenario",
    ["normal", "shortage", "specialist", "road_closure"]
)

routing_algorithm = st.sidebar.selectbox(
    "Routing Algorithm",
    ["astar", "dijkstra"]
)

dispatch_algorithm = st.sidebar.selectbox(
    "Dispatch Algorithm",
    ["csp", "backtracking", "greedy"]
)

run_simulation = st.sidebar.button(
    "Run Simulation",
    type="primary"
)


# Execute the integrated AI system
if run_simulation:
    with st.spinner("Running AI simulation..."):

        st.session_state["results"] = run_pipeline(
            scenario_name=scenario,
            routing_algorithm=routing_algorithm,
            dispatch_algorithm=dispatch_algorithm
        )


# Wait until the user runs a simulation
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
    f"Scenario: {results['scenario_name']} | "
    f"Routing: {results['routing_algorithm']} | "
    f"Dispatch: {results['dispatch_algorithm']}"
)

total = metrics["total_requirements"]
assigned = metrics["assigned_requirements"]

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
    "Total Travel Time",
    f"{metrics['total_travel_time']} min"
)

col4.metric(
    "Unassigned Requirements",
    metrics["unassigned_requirements"]
)

st.progress(coverage / 100)

if metrics["unassigned_requirements"] > 0:
    st.warning("Some emergency requirements remain unfulfilled.")
else:
    st.success("All emergency requirements fulfilled.")


# Dispatch decisions
st.divider()
st.subheader("Dispatch Decisions")

assignment_df = pd.DataFrame(assignments)

if not assignment_df.empty:
    st.dataframe(
        assignment_df[
            [
                "incident_id",
                "priority",
                "capability",
                "responder_id",
                "travel_time",
                "status"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No resource assignments required.")


# Knowledge base and reasoning
# Knowledge base and reasoning
st.divider()
st.subheader("Knowledge Representation & Reasoning")

st.caption(
    "Explore how the knowledge base derives priorities "
    "and resource requirements through forward chaining."
)

capability_names = {
    "bls": "Basic Life Support (BLS)",
    "als": "Advanced Life Support (ALS)",
    "fire_suppression": "Fire Suppression",
    "rescue_tools": "Rescue Equipment",
    "aerial": "Aerial Ladder"
}

for assessment in results["assessments"]:

    data = assessment.to_dict()

    with st.expander(
        f"{data['incident_id']} | "
        f"{data['type'].title()} | "
        f"{data['priority']} Priority"
    ):

        col1, col2, col3 = st.columns(3)

        col1.metric("Priority", data["priority"])

        col2.metric(
            "Response Target",
            f"{data['target_response_minutes']} min"
        )

        col3.metric(
            "Resources Required",
            len(data["requirements"])
        )

        # Required capabilities
        capabilities = [
            capability_names.get(
                req["capability"],
                req["capability"].replace("_", " ").title()
            )
            for req in data["requirements"]
        ]

        st.markdown("**Required Capabilities**")
        st.write(" • ".join(capabilities) or "None")

        st.caption(
            f"{len(data['rules_fired'])} rules fired | "
            f"{max(0, len(data['forward_chaining_rounds']) - 1)} "
            "inference rounds"
        )

        # Separate reasoning details into tabs
        tab1, tab2, tab3 = st.tabs([
            "Forward Chaining",
            "Rules Fired",
            "Explanation"
        ])

        with tab1:

            rounds = []

            for number, facts in enumerate(
                data["forward_chaining_rounds"]
            ):
                rounds.append({
                    "Stage": (
                        "Initial Facts" if number == 0
                        else f"Round {number}"
                    ),
                    "Facts": "\n".join(facts)
                })

            st.dataframe(
                pd.DataFrame(rounds),
                hide_index=True,
                use_container_width=True,
                height=250
            )

        with tab2:

            st.dataframe(
                pd.DataFrame({
                    "Rule": data["rules_fired"]
                }),
                hide_index=True,
                use_container_width=True,
                height=250
            )

        with tab3:

            explanation = data["explanation"].replace(
                "Incident Incident", "Incident", 1
            )

            st.code(
                explanation,
                language=None,
                wrap_lines=True
            )

# Dispatch algorithm comparison
st.divider()
st.subheader("Dispatch Algorithm Comparison")

st.caption(
    "Compare allocation algorithms using identical "
    "incident assessments, responders and travel times."
)

if st.button("Compare Algorithms"):

    comparison = []

    for algorithm in ["csp", "backtracking", "greedy"]:

        output = dispatch(
            results["assessments"],
            results["responders"],
            results["travel_times"],
            algorithm=algorithm
        )

        m = output["metrics"]

        comparison.append({
            "Algorithm": algorithm.upper(),
            "Assigned": m["assigned_requirements"],
            "Unassigned": m["unassigned_requirements"],
            "Travel Time (min)": m["total_travel_time"],
            "Weighted Travel Time": m["weighted_travel_time"],
            "Nodes Explored": m["nodes_explored"],
            "Execution Time (ms)": round(
                m["execution_time"] * 1000, 4
            )
        })

    comparison_df = pd.DataFrame(comparison)

    st.dataframe(
        comparison_df,
        hide_index=True,
        use_container_width=True
    )

    st.markdown("#### Resource Allocation Comparison")

    st.bar_chart(
        comparison_df.set_index("Algorithm")[
            ["Assigned", "Unassigned"]
        ]
    )