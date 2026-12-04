"""Mini Courier Planner. Run each phase individually or run the full system."""
import argparse
from pathlib import Path
from data import load_dataset, show_parcels
from sorting import merge_sort
from packing import select_parcels, print_dp
from graph import distance_matrix, reconstruct_path
from routing import delivery_points, nearest_neighbor, expand_route


def run(filename, stage="all"):
    parcels, graph, locations, capacity, depot = load_dataset(filename)
    print("MINI COURIER PLANNER | Design and Analysis of Algorithms")
    print("=" * 72)

    if stage in ("all", "design"):
        print("\nPHASE 1: DATA AND GRAPH DESIGN")
        print(f"Depot: {locations[depot]} | Vehicle capacity: {capacity} kg")
        print(f"Parcels: {len(parcels)} | Locations: {len(graph)} | Roads: {sum(map(len, graph.values())) // 2}")
        show_parcels(parcels, locations)
        print("\nWeighted adjacency list:")
        for node, neighbors in graph.items():
            print(node, locations[node], "->", neighbors)
        print("\nMerge sort -> Knapsack DP -> Dijkstra -> Nearest-neighbor TSP")
        if stage == "design":
            return

    ordered = merge_sort(parcels)
    if stage in ("all", "sort"):
        print("\nPHASE 2A: MERGE SORT (deadline ascending, priority descending)")
        show_parcels(ordered, locations)
        print("Sorted IDs:", " -> ".join(p.id for p in ordered))
        if stage == "sort":
            return

    value, chosen, dp = select_parcels(ordered, capacity)
    if stage in ("all", "pack"):
        print("\nPHASE 2B: 0/1 KNAPSACK")
        if capacity <= 30 and len(parcels) <= 20:
            print_dp(ordered, dp, capacity)
        else:
            print(f"DP table: {len(dp)} rows x {capacity + 1} columns")
        print("\nSelected parcels:")
        show_parcels(chosen, locations)
        print(f"Maximum total priority: {value}")
        print(f"Vehicle load: {sum(p.weight for p in chosen)} / {capacity} kg")
        if stage == "pack":
            return

    stops = delivery_points(chosen)
    nodes = [depot] + stops
    distances, parents = distance_matrix(graph, nodes)
    if stage in ("all", "paths"):
        print("\nPHASE 3A: DIJKSTRA SHORTEST PATHS")
        print("Shortest paths from the depot:")
        for node in sorted(graph):
            path = reconstruct_path(parents[depot], depot, node)
            print(f"Node {node}: distance={distances[depot][node]}, path={path or 'unreachable'}")
        print("\nDistance matrix (delivery stops and depot):")
        if len(nodes) <= 15:
            print(f"{'From/To':<9}" + "".join(f"{n:>6}" for n in nodes))
            for a in nodes:
                print(f"{a:<9}" + "".join(f"{distances[a][b]:>6}" for b in nodes))
        else:
            print(f"{len(nodes)} x {len(nodes)} matrix computed.")
        if stage == "paths":
            return

    route, length = nearest_neighbor(distances, depot, stops)
    full_path = expand_route(route, parents)
    print("\nPHASE 3B: NEAREST-NEIGHBOR TSP")
    print("Delivery stops:", stops)
    print("Delivery order:", " -> ".join(map(str, route)))
    for a, b in zip(route, route[1:]):
        print(f"{locations[a]} -> {locations[b]}: {distances[a][b]} units")
    print(f"Total route length: {length} units")
    print("Actual road path:", " -> ".join(map(str, full_path)))
    print("\nComplete: packing and route successfully planned.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default=str(Path(__file__).parent / "datasets" / "sample.json"))
    parser.add_argument("--stage", choices=["design", "sort", "pack", "paths", "route", "all"], default="all")
    args = parser.parse_args()
    try:
        run(args.data, args.stage)
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Planner error: {error}\n")
