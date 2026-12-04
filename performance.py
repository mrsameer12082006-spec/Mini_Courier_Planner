"""Phase 4: repeatable benchmarks, correctness checks, CSV and charts."""
import csv
import random
from itertools import combinations
from pathlib import Path
from time import perf_counter

from data import Parcel, make_graph
from sorting import merge_sort, parcel_key
from packing import select_parcels, max_priority_1d
from graph import distance_matrix
from routing import delivery_points, nearest_neighbor, expand_route

OUTPUT = Path(__file__).parent / "outputs"


def generate_dataset(count, nodes, seed=42):
    """A connected graph and random parcels with repeatable seed."""
    rng = random.Random(seed)
    locations = {i: str(i) for i in range(nodes)}
    roads = [(i - 1, i, rng.randint(1, 15)) for i in range(1, nodes)]
    for _ in range(2 * nodes):
        a, b = rng.sample(range(nodes), 2)
        roads.append((a, b, rng.randint(1, 25)))
    parcels = [
        Parcel(f"P{i}", rng.randint(1, 10), rng.randint(10, 100),
               rng.randint(1, 7), rng.randint(1, nodes - 1))
        for i in range(count)
    ]
    return parcels, make_graph(locations, roads)


def brute_force(parcels, capacity):
    best = 0
    for k in range(len(parcels) + 1):
        for group in combinations(parcels, k):
            if sum(p.weight for p in group) <= capacity:
                best = max(best, sum(p.priority for p in group))
    return best


def timed(function, *args):
    """Use the best of three runs, measured in milliseconds."""
    times = []
    for _ in range(3):
        start = perf_counter()
        result = function(*args)
        times.append((perf_counter() - start) * 1000)
    return result, min(times)


def verify_route(graph, route, stops, total, distances, parents):
    if route[0] != 0 or route[-1] != 0 or sorted(route[1:-1]) != sorted(stops):
        return False
    if sum(distances[a][b] for a, b in zip(route, route[1:])) != total:
        return False
    path = expand_route(route, parents)
    try:
        actual = sum(min(w for node, w in graph[a] if node == b)
                     for a, b in zip(path, path[1:]))
    except ValueError:
        return False
    return actual == total


def benchmark():
    print("PHASE 4: PERFORMANCE AND CORRECTNESS TESTING")
    print("\nKnapsack DP vs exhaustive search")
    for seed in range(5):
        parcels, _ = generate_dataset(10, 12, seed)
        best, _, _ = select_parcels(parcels, 20)
        expected = brute_force(parcels, 20)
        assert best == expected
        print(f"Trial {seed + 1}: DP={best}, Brute force={expected}, PASS")

    print("\nTest sizes: 10, 50, 100, 200, 400 parcels")
    print("Times (ms) are best of three runs. Exact timings vary by computer.")
    fields = ["parcels", "nodes", "capacity", "merge_sort_ms", "builtin_sort_ms",
              "knapsack_2d_ms", "knapsack_1d_ms", "dijkstra_ms", "tsp_ms", "route_length", "status"]
    rows = []
    print(f"{'Parcels':>7} {'Nodes':>5} {'Merge':>9} {'Built-in':>9} {'DP 2D':>9} {'DP 1D':>9} {'Dijkstra':>9} {'TSP':>9}  Status")
    for count, nodes, capacity in [(10, 15, 20), (50, 60, 100), (100, 120, 200),
                                   (200, 250, 400), (400, 500, 800)]:
        parcels, graph = generate_dataset(count, nodes)
        ordered, sort_ms = timed(merge_sort, parcels)
        expected, builtin_ms = timed(lambda p: sorted(p, key=parcel_key), parcels)
        (value, chosen, _), pack_ms = timed(select_parcels, ordered, capacity)
        one_d, one_d_ms = timed(max_priority_1d, ordered, capacity)
        stops = delivery_points(chosen)
        (distances, parents), dijkstra_ms = timed(distance_matrix, graph, [0] + stops)
        (route, length), tsp_ms = timed(nearest_neighbor, distances, 0, stops)

        assert ordered == expected
        assert sum(p.weight for p in chosen) <= capacity
        assert sum(p.priority for p in chosen) == value == one_d
        assert verify_route(graph, route, stops, length, distances, parents)
        row = [count, nodes, capacity, sort_ms, builtin_ms, pack_ms, one_d_ms,
               dijkstra_ms, tsp_ms, length, "PASS"]
        rows.append(dict(zip(fields, row)))
        print(f"{count:>7} {nodes:>5} {sort_ms:>9.3f} {builtin_ms:>9.3f} {pack_ms:>9.3f} "
              f"{one_d_ms:>9.3f} {dijkstra_ms:>9.3f} {tsp_ms:>9.3f}  PASS")
    OUTPUT.mkdir(exist_ok=True)
    with (OUTPUT / "runtime_results.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    create_charts(rows)
    print("\nSaved runtime_results.csv, runtime_chart.png, comparison_chart.png in outputs/")
    print("All performance and correctness checks passed.")


def create_charts(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.style.use("seaborn-v0_8-whitegrid")
    series = [("merge_sort_ms", "Merge sort"), ("knapsack_2d_ms", "Knapsack DP"),
              ("dijkstra_ms", "Dijkstra (all stops)"), ("tsp_ms", "Nearest neighbor")]
    colors = ["#2563eb", "#0d9488", "#d97706", "#7c3aed"]
    fig, ax = plt.subplots(figsize=(9, 5.3))
    for (key, label), color in zip(series, colors):
        ax.plot([row["parcels"] for row in rows], [row[key] for row in rows],
                marker="o", linewidth=2, label=label, color=color)
    ax.set(title="Courier planner: performance by dataset size",
           xlabel="Number of parcels", ylabel="Runtime (ms, log scale)", yscale="log")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT / "runtime_chart.png", dpi=160)
    plt.close(fig)

    last = rows[-1]
    series = [("merge_sort_ms", "Merge sort"), ("builtin_sort_ms", "Built-in sort"),
              ("knapsack_2d_ms", "Knapsack 2D"), ("knapsack_1d_ms", "Knapsack 1D"),
              ("dijkstra_ms", "Dijkstra"), ("tsp_ms", "Nearest neighbor")]
    fig, ax = plt.subplots(figsize=(9, 5.3))
    bars = ax.barh([label for _, label in series], [last[key] for key, _ in series],
                   color=["#2563eb", "#93c5fd", "#0d9488", "#5eead4", "#d97706", "#7c3aed"])
    ax.set_xscale("log")
    ax.set(title="Algorithm runtime comparison | 400 parcels", xlabel="Runtime (ms, log scale)")
    ax.bar_label(bars, fmt="%.3f", padding=4, fontsize=9)
    ax.set_xlim(right=max(last[key] for key, _ in series) * 3)
    fig.tight_layout()
    fig.savefig(OUTPUT / "comparison_chart.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    benchmark()
