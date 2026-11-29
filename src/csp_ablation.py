"""Compare MRV and forward checking independently on the scenarios"""

import argparse
import csv
import platform
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.csp import solve_csp
from src.evaluation import prepare_dispatch_inputs
from src.simulation import list_scenarios, load_scenario

# configuration name, use MRV, use forward checking
CONFIGURATIONS = (
    ("backtracking", False, False),
    ("mrv_only", True, False),
    ("forward_checking_only", False, True),
    ("mrv_and_forward_checking", True, True),
)

RESULTS_FOLDER = Path(__file__).resolve().parents[1] / "assets" / "evaluation"

def evaluate_scenario(name, repeats=10, warmup=True):
    """Use identical inputs for every configuration and time only the solver"""
    if repeats < 1:
        raise ValueError("Repeats must be at least one")

    inputs = prepare_dispatch_inputs(load_scenario(name))
    runs = {label: [] for label, _, _ in CONFIGURATIONS}

    # Warm up each configuration once and exclude these runs from timings
    if warmup:
        for _, mrv, fc in CONFIGURATIONS:
            solve_csp(*inputs, use_mrv=mrv, use_forward_checking=fc)

    # Rotate execution order to reduce systematic timing order effects
    for repeat in range(repeats):
        offset = repeat % len(CONFIGURATIONS)
        order = CONFIGURATIONS[offset:] + CONFIGURATIONS[:offset]
        for label, mrv, fc in order:
            result = solve_csp(*inputs, use_mrv=mrv, use_forward_checking=fc)
            runs[label].append(result)

    baseline = runs["backtracking"][0]
    rows = []
    for label, mrv, fc in CONFIGURATIONS:
        results = runs[label]
        first = results[0]
        for result in results:
            if not result["optimal"] or result["score"] != baseline["score"]:
                raise AssertionError(f"{name}: {label} disagrees with baseline score")
            if result["nodes_explored"] != first["nodes_explored"]:
                raise AssertionError(f"{name}: {label} has inconsistent node counts")
            assigned = [r for r in result["assignment"].values() if r is not None]
            if len(assigned) != len(set(assigned)):
                raise AssertionError(f"{name}: {label} double-booked a responder")

        nodes = first["nodes_explored"]
        rows.append({
            "scenario": name,
            "configuration": label,
            "mrv": mrv,
            "forward_checking": fc,
            "roles_needed": len(first["variables"]),
            "roles_assigned": sum(r is not None for r in first["assignment"].values()),
            "score": first["score"],
            "nodes_explored": nodes,
            "node_reduction_percent": round(100 * (baseline["nodes_explored"] - nodes) / baseline["nodes_explored"], 2),
            "median_time_ms": round(median(r["execution_time"] for r in results) * 1000, 4),
            "repeats": repeats,
            "python_version": platform.python_version(),
            "platform": platform.platform(),
        })
    return rows

def save_results(rows, folder=RESULTS_FOLDER):
    """Write new ablation outputs without replacing existing evaluation files"""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    csv_path = folder / "csp_ablation.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    scenarios = list(dict.fromkeys(row["scenario"] for row in rows))
    lookup = {(row["scenario"], row["configuration"]): row for row in rows}
    labels = ["Basic backtracking", "MRV only", "Forward checking only", "MRV + FC"]
    fig, axes = plt.subplots(2, 1, figsize=(12, 9), layout="constrained")
    width = 0.19
    for i, (label, _, _) in enumerate(CONFIGURATIONS):
        positions = [j + (i - 1.5) * width for j in range(len(scenarios))]
        for ax, metric in zip(axes, ("nodes_explored", "median_time_ms")):
            values = [lookup[(name, label)][metric] for name in scenarios]
            ax.bar(positions, values, width=width, label=labels[i])
    for ax in axes:
        ax.set_xticks(range(len(scenarios)), [s.replace("_", " ") for s in scenarios], rotation=15, ha="right")
        ax.grid(axis="y", alpha=0.25)
        ax.set_axisbelow(True)
    # Log scales make both small and knowledge intensive scenarios visible
    axes[0].set_yscale("log")
    axes[0].set_ylabel("Recursive nodes (log scale)")
    axes[0].set_title("Search effort")
    axes[0].legend(ncol=2)
    if all(row["median_time_ms"] > 0 for row in rows):
        axes[1].set_yscale("log")
        axes[1].set_ylabel("Median solver time (ms, log scale)")
    else:
        axes[1].set_ylabel("Median solver time (ms)")
    axes[1].set_title("Execution time")
    fig.suptitle("CSP heuristic ablation across predefined scenarios")
    fig.savefig(folder / "csp_ablation.png", dpi=180)
    plt.close(fig)
    return csv_path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeats", type=int, default=10)
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be at least one")

    rows = []
    for name in list_scenarios():
        print(f"\n=== {name} ===", flush=True)
        scenario_rows = evaluate_scenario(name, repeats=args.repeats)
        rows.extend(scenario_rows)
        for row in scenario_rows:
            print(
                f"{row['configuration']:28s} "
                f"nodes={row['nodes_explored']:7d} "
                f"reduction={row['node_reduction_percent']:7.2f}% "
                f"median_ms={row['median_time_ms']:9.4f} "
                f"score={row['score']}", flush=True
            )

    path = save_results(rows)
    print(f"\nAll configurations matched the baseline objective score.")
    print(f"Results saved to {path}")
    print(f"Chart saved to {path.with_suffix('.png')}")

if __name__ == "__main__":
    main()