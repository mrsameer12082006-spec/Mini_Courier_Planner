# Mini Courier Planner — DAA Capstone

A Python-based delivery planner that prioritizes shipments, selects the best cargo for a capacity-limited vehicle, computes shortest paths on a road graph, and constructs an approximate closed delivery tour.

## Setup

Use Python 3.10 or later. Open this folder in VS Code and open a terminal.

```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
python performance.py
```

On Windows, replace `python` with `py` if necessary.

## Algorithm pipeline

```mermaid
flowchart TD
    A[Parcel dataset and road network] --> B[Stable merge sort by deadline and priority]
    B --> C[0/1 knapsack DP and backtracking]
    C --> D[Unique selected delivery points]
    D --> E[Dijkstra shortest distances]
    A --> E
    E --> F[Nearest-neighbor TSP]
    F --> G[Route, distance and actual road path]
```

| Phase | Implementation | Evidence |
|---|---|---|
| 1: Design | `data.py`, `datasets/sample.json` and design diagram | `python main.py --stage design` |
| 2: Prioritization and packing | `sorting.py`, `packing.py` | `python main.py --stage sort`, `python main.py --stage pack` |
| 3: Routing | `graph.py`, `routing.py` | `python main.py --stage paths`, `python main.py --stage route` |
| 4: Testing and optimization | `test_planner.py`, `performance.py` | Test results, CSV and two plots under `outputs/` |
| 5: Documentation and demonstration | `main.py`, README, `PROJECT_REPORT.md` | Full console output and screen captures |

## Sample result

- Dataset: 8 parcels, 7 locations, 12 undirected roads; capacity 16 kg.
- Sorted IDs: C103, C107, C104, C101, C108, C105, C102, C106.
- Chosen parcels: C103, C107, C101, C108, C105.
- Total weight: **16 kg / 16 kg**.
- Maximum combined priority: **220**.
- Route: **0 → 3 → 2 → 1 → 5 → 6 → 0**.
- Route length: **39 units** (nearest-neighbor approximation).
- Full road path: 0 → 3 → 2 → 1 → 2 → 5 → 6 → 3 → 0.

## Complexity

| Algorithm | Time | Auxiliary space |
|---|---|---|
| Merge sort | O(n log n) | O(n) |
| 0/1 knapsack (2D) | O(nW) | O(nW) |
| 0/1 knapsack (1D, value only) | O(nW) | O(W) |
| Heap Dijkstra, one source | O((V+E) log V) on simple graphs | O(V+E) worst case for heap |
| Dijkstra from depot and k stops | O((k+1)(V+E) log V) | O((k+1)V + E) including cached tables and heap |
| Nearest-neighbor tour, given distances | O(k²) | O(k) |

Here n = parcels, W = integer vehicle capacity, V = road nodes, E = roads and k = distinct selected destinations. The route is approximate, whereas the packing objective is solved exactly.

## Other input and screenshot commands

```bash
python main.py --stage design
python main.py --stage sort
python main.py --stage pack
python main.py --stage paths
python main.py --stage route
python main.py --data datasets/large.json --stage route
```

The performance script generates seeded connected graphs and datasets containing 10, 50, 100, 200 and 400 parcels. The large JSON dataset is an additional reusable input. Runtime depends on the computer, so rerun the benchmark and use the generated results from the same run in your report.

## Limitations

- Sorting makes urgency visible, but selection maximizes the supplied priority scores: a deadline is not a hard constraint.
- One vehicle, one trip, positive integer parcel weights, non-negative road lengths.
- Nearest-neighbor does not guarantee the globally shortest tour.
- Unreachable stops are detected and reported; the planner does not automatically choose a different parcel set.
- The physical road path can revisit an intermediate node even when each planned delivery stop appears once in the tour.

Future improvements: deadline-aware packing and routing, 2-opt local improvement, multiple vehicles, and target-limited Dijkstra searches.

## Submission

Use the code as a learning and adaptation starting point. Run it yourself, understand each implementation, record your own output screenshots, and complete the report draft with your details according to your course's rules. See `SCREENSHOT_GUIDE.md`.
