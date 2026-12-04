"""Phase 1: courier data loading and input validation."""
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Parcel:
    id: str
    weight: int
    priority: int
    deadline: int
    destination: int


def make_graph(locations, roads):
    """Store a two-way, non-negative weighted graph as an adjacency list."""
    graph = {int(node): [] for node in locations}
    for a, b, distance in roads:
        if a not in graph or b not in graph or distance < 0:
            raise ValueError("Invalid road: unknown node or negative distance.")
        graph[a].append((b, distance))
        graph[b].append((a, distance))
    return graph


def load_dataset(filename):
    data = json.loads(Path(filename).read_text(encoding="utf-8"))
    locations = {int(node): name for node, name in data["locations"].items()}
    parcels = [Parcel(**item) for item in data["parcels"]]
    capacity, depot = data["capacity"], data["depot"]
    if not isinstance(capacity, int) or capacity < 0 or depot not in locations:
        raise ValueError("Invalid capacity or depot.")
    if len({parcel.id for parcel in parcels}) != len(parcels):
        raise ValueError("Parcel IDs must be unique.")
    for p in parcels:
        if (not isinstance(p.weight, int) or p.weight <= 0
                or p.priority < 0 or p.deadline < 0
                or p.destination not in locations or p.destination == depot):
            raise ValueError("Invalid parcel: " + p.id)
    return parcels, make_graph(locations, data["roads"]), locations, capacity, depot


def show_parcels(parcels, locations):
    print(f"{'ID':<7} {'kg':>4} {'Priority':>9} {'Deadline':>9}  Destination")
    print("-" * 60)
    for p in parcels:
        print(f"{p.id:<7} {p.weight:>4} {p.priority:>9} {p.deadline:>9}  {locations[p.destination]}")
