"""Independent correctness and edge-case tests. Run python -m unittest -v."""
import unittest
from itertools import permutations
from math import inf
from pathlib import Path

from data import Parcel, load_dataset
from sorting import merge_sort, parcel_key
from packing import select_parcels, max_priority_1d
from graph import dijkstra, distance_matrix, reconstruct_path
from routing import delivery_points, nearest_neighbor, expand_route
from performance import brute_force, generate_dataset, verify_route


class CourierTests(unittest.TestCase):
    def setUp(self):
        self.parcels, self.graph, _, self.capacity, self.depot = load_dataset(
            Path(__file__).parent / "datasets" / "sample.json"
        )

    def test_sorting(self):
        self.assertEqual(merge_sort(self.parcels), sorted(self.parcels, key=parcel_key))
        a = Parcel("A", 1, 5, 1, 1)
        b = Parcel("B", 1, 5, 1, 2)
        self.assertEqual(merge_sort([a, b]), [a, b])
        self.assertEqual(merge_sort([]), [])

    def test_optimal_packing(self):
        value, chosen, _ = select_parcels(self.parcels, self.capacity)
        self.assertEqual(value, 220)
        self.assertEqual(value, brute_force(self.parcels, self.capacity))
        self.assertEqual(value, sum(p.priority for p in chosen))
        self.assertLessEqual(sum(p.weight for p in chosen), self.capacity)

    def test_empty_and_zero_capacity(self):
        self.assertEqual(select_parcels([], 5)[0:2], (0, []))
        self.assertEqual(select_parcels(self.parcels, 0)[0:2], (0, []))

    def test_1d_optimization(self):
        for seed in range(5):
            parcels, _ = generate_dataset(10, 10, seed)
            self.assertEqual(max_priority_1d(parcels, 20), brute_force(parcels, 20))

    def test_shortest_paths(self):
        # Independent Floyd-Warshall reference for every sample node pair.
        nodes = list(self.graph)
        reference = {a: {b: 0 if a == b else inf for b in nodes} for a in nodes}
        for a in nodes:
            for b, weight in self.graph[a]:
                reference[a][b] = min(reference[a][b], weight)
        for k in nodes:
            for a in nodes:
                for b in nodes:
                    reference[a][b] = min(reference[a][b], reference[a][k] + reference[k][b])
        for a in nodes:
            self.assertEqual(dijkstra(self.graph, a)[0], reference[a])

    def test_delivery_tour(self):
        _, chosen, _ = select_parcels(merge_sort(self.parcels), self.capacity)
        stops = delivery_points(chosen)
        distances, parents = distance_matrix(self.graph, [0] + stops)
        route, total = nearest_neighbor(distances, 0, stops)
        self.assertEqual(total, 39)
        self.assertTrue(verify_route(self.graph, route, stops, total, distances, parents))
        exact = min(sum(distances[a][b] for a, b in zip((0,) + p, p + (0,)))
                    for p in permutations(stops))
        self.assertGreaterEqual(total, exact)

    def test_duplicate_delivery_point(self):
        a = Parcel("A", 1, 5, 1, 2)
        b = Parcel("B", 1, 5, 1, 2)
        self.assertEqual(delivery_points([a, b]), [2])

    def test_unreachable_destination(self):
        graph = {0: [(1, 2)], 1: [(0, 2)], 2: []}
        distances, parents = distance_matrix(graph, [0, 2])
        self.assertEqual(distances[0][2], inf)
        self.assertEqual(reconstruct_path(parents[0], 0, 2), [])
        with self.assertRaisesRegex(ValueError, "unreachable"):
            nearest_neighbor(distances, 0, [2])

    def test_no_delivery_stops(self):
        distances, parents = distance_matrix(self.graph, [0])
        route, length = nearest_neighbor(distances, 0, [])
        self.assertEqual((route, length), ([0, 0], 0))
        self.assertEqual(expand_route(route, parents), [0])


if __name__ == "__main__":
    unittest.main()
