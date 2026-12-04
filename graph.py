"""Phase 3: Dijkstra with a min-heap and path reconstruction."""
import heapq
from math import inf


def dijkstra(graph, source):
    if source not in graph:
        raise ValueError("Source is not in graph.")
    distances = {node: inf for node in graph}
    parents = {node: None for node in graph}
    distances[source] = 0
    heap = [(0, source)]

    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edges.")
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                parents[neighbor] = node
                heapq.heappush(heap, (candidate, neighbor))
    return distances, parents


def reconstruct_path(parents, source, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        if node == source:
            return path[::-1]
        node = parents[node]
    return []


def distance_matrix(graph, stops):
    """Run Dijkstra once from each needed node; cache distance and parent maps."""
    distances, parents = {}, {}
    for node in sorted(set(stops)):
        distances[node], parents[node] = dijkstra(graph, node)
    return distances, parents
