"""Phase 3: nearest-neighbor approximation for a closed delivery tour."""
from math import inf
from graph import reconstruct_path


def delivery_points(parcels):
    return sorted({p.destination for p in parcels})


def nearest_neighbor(distances, depot, stops):
    unvisited = set(stops) - {depot}
    route = [depot]
    total = 0
    current = depot
    while unvisited:
        # Node ID breaks distance ties, giving repeatable output.
        next_stop = min(unvisited, key=lambda node: (distances[current][node], node))
        distance = distances[current][next_stop]
        if distance == inf:
            raise ValueError("At least one delivery location is unreachable.")
        route.append(next_stop)
        total += distance
        unvisited.remove(next_stop)
        current = next_stop

    if distances[current][depot] == inf:
        raise ValueError("No route back to the depot.")
    route.append(depot)
    total += distances[current][depot]
    return route, total


def expand_route(route, parents):
    full_path = [route[0]]
    for a, b in zip(route, route[1:]):
        leg = reconstruct_path(parents[a], a, b)
        if not leg:
            raise ValueError(f"No path between {a} and {b}.")
        full_path.extend(leg[1:])
    return full_path
