# Mini Courier Planner — Design and Analysis of Algorithms (DAA) Capstone Project

**Author:** Sameer Mishra  
**Roll Number:** 2501420044  
**Course:** Design and Analysis of Algorithms (DAA)  

A Python-based courier delivery planning system that models parcel logistics and road networks, prioritizes shipments with **Merge Sort**, selects the optimal vehicle cargo via **0/1 Knapsack Dynamic Programming**, computes shortest road paths using **Dijkstra's Algorithm**, and constructs an approximate closed delivery tour using **Nearest-Neighbor TSP**.

---

## Project File Structure

```text
Mini_Courier_Planner/
├── main.py                      # CLI entry point & full 5-phase pipeline orchestrator
├── data.py                      # Phase 1: Parcel dataclass, JSON loader & graph validation
├── sorting.py                   # Phase 2A: Stable Merge Sort (deadline asc, priority desc)
├── packing.py                   # Phase 2B: 0/1 Knapsack DP (2D backtracking & 1D optimization)
├── graph.py                     # Phase 3A: Min-heap Dijkstra & shortest-path reconstruction
├── routing.py                   # Phase 3B: Nearest-neighbor TSP tour & road path expansion
├── test_planner.py              # Phase 4: 9 unit tests (including Floyd-Warshall cross-check)
├── performance.py               # Phase 4: Exhaustive DP verification, scaling benchmarks & charts
├── requirements.txt             # Python dependencies (matplotlib)
├── README.md                    # Phase-wise documentation & project guide
├── PROJECT_REPORT.md            # Complete phase-wise DAA capstone report
├── SCREENSHOT_GUIDE.md          # Original checklist reference
├── datasets/
│   ├── sample.json              # Sample 8-parcel, 7-node, 12-road dataset (16 kg capacity)
│   └── large.json               # Larger reusable JSON dataset for route testing
├── outputs/
│   ├── runtime_results.csv      # Benchmark timings across 10–400 parcels
│   ├── runtime_chart.png        # Scaling chart (runtime vs number of parcels)
│   ├── comparison_chart.png     # Algorithm runtime comparison at 400 parcels
│   ├── benchmark_output.txt     # Saved console benchmark reference
│   ├── demo_output.txt          # Saved full pipeline reference output
│   ├── large_route.txt          # Saved large dataset route output
│   └── test_results.txt         # Saved unit test log
└── screenshots/
    ├── 01_parcel_data.png       # Phase 1: Parcel dataset table
    ├── 02_graph_design.png      # Phase 1: Weighted adjacency list representation
    ├── 03_system_workflow.png   # Phase 1: End-to-end system workflow diagram
    ├── 04_sorting.png           # Phase 2: Merge sort output
    ├── 05_dp_table.png          # Phase 2: 0/1 Knapsack DP table
    ├── 06_packing_result.png    # Phase 2: Selected parcels, max priority & vehicle load
    ├── 07_dijkstra.png          # Phase 3: Dijkstra shortest paths & stop distance matrix
    ├── 08_tsp_route.png         # Phase 3: Nearest-neighbor TSP order & road path
    ├── 09_correctness_tests.png # Phase 4: 9 passing unit tests
    ├── 10_performance_testing.png # Phase 4: Brute-force trials & benchmark table
    ├── 11_runtime_chart.png     # Phase 4: Runtime scaling chart
    ├── 12_comparison_chart.png  # Phase 4: 400-parcel algorithm comparison chart
    └── 13_final_output.png      # Phase 5: Complete integrated program output
```

---

## Setup and Usage

Requires **Python 3.10+** (`py` on Windows if `python` is not mapped).

```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
python performance.py
```

### Stage-by-Stage Commands

```bash
python main.py --stage design   # Phase 1: Parcel data & weighted adjacency list
python main.py --stage sort     # Phase 2A: Merge sort prioritization
python main.py --stage pack     # Phase 2B: 0/1 Knapsack DP table & chosen cargo
python main.py --stage paths    # Phase 3A: Dijkstra shortest paths & distance matrix
python main.py --stage route    # Phase 3B: Nearest-neighbor TSP tour & road path
python main.py --data datasets/large.json --stage route
```

---

## Phase-Wise Implementation & Rubric Mapping

### Phase 1 — Courier Problem Design and Planning

- **Problem Design & Data Model (`data.py`, `datasets/sample.json`):**
  - Each `Parcel` stores `id` (unique string), `weight` (positive integer kg), `priority` (non-negative integer), `deadline` (non-negative days), and `destination` (valid node ID excluding depot).
  - The road network is modeled as an **undirected, non-negative weighted graph** stored as an adjacency list (`make_graph`), with node `0` designated as the `Depot`.
  - Input validation checks positive parcel weights, unique IDs, valid destinations, non-negative road weights, and valid capacity (`16 kg` in `sample.json` with 8 parcels, 7 locations, and 12 roads).
- **Algorithm Pipeline:**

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

- **Screenshots (Phase 1):**

  **1. Parcel Dataset (`python main.py --stage design`)**  
  ![Parcel Data](screenshots/01_parcel_data.png)

  **2. Weighted Adjacency List (`python main.py --stage design`)**  
  ![Graph Design](screenshots/02_graph_design.png)

  **3. System Workflow Diagram**  
  ![System Workflow](screenshots/03_system_workflow.png)

---

### Phase 2 — Package Prioritization and Box Filling

- **Prioritization (`sorting.py`):**
  - Implemented a custom recursive, stable **Merge Sort** (`O(n log n)` time, `O(n)` space) using `parcel_key(parcel) = (parcel.deadline, -parcel.priority)` so urgent parcels appear first and ties break in favor of higher priority.
  - Sample sorted order: `C103 -> C107 -> C104 -> C101 -> C108 -> C105 -> C102 -> C106`.
- **Box Filling (`packing.py`):**
  - Because parcels cannot be split, **0/1 Knapsack Dynamic Programming** (`select_parcels`) builds a 2D table `dp[i][w]` (`O(nW)` time and space) and backtracks to recover the optimal subset.
  - Sample optimal selection: `C103`, `C107`, `C101`, `C108`, `C105` -> **16 / 16 kg**, maximum combined priority **220**.
  - Also provides `max_priority_1d` (`O(W)` auxiliary space) for memory optimization comparison.
- **Screenshots (Phase 2):**

  **4. Merge Sort Output (`python main.py --stage sort`)**  
  ![Merge Sort](screenshots/04_sorting.png)

  **5. 0/1 Knapsack DP Table (`python main.py --stage pack`)**  
  ![DP Table](screenshots/05_dp_table.png)

  **6. Selected Parcels & Optimal Load (`python main.py --stage pack`)**  
  ![Packing Result](screenshots/06_packing_result.png)

---

### Phase 3 — Route Maker and Graph Processing

- **Shortest Paths (`graph.py`):**
  - **Dijkstra's Algorithm** (`dijkstra`) uses a `heapq` min-heap (`O((V+E) log V)` per source on simple graphs) to compute shortest distances and `parents` maps from the depot and each distinct selected delivery stop (`distance_matrix`, caching results for `O((k+1)(V+E) log V)` total time).
- **Overall Delivery Route (`routing.py`):**
  - `delivery_points` extracts unique destination nodes (`[1, 2, 3, 5, 6]` for the sample).
  - **Nearest-Neighbor TSP** (`nearest_neighbor`, `O(k²)`) greedily visits the closest unvisited stop (breaking ties deterministically by node ID) and returns to the depot:
    - Delivery order: `0 -> 3 -> 2 -> 1 -> 5 -> 6 -> 0`
    - Total route length: **39 units** (`4 + 6 + 3 + 11 + 2 + 13`)
    - Expanded physical road path (`expand_route`): `0 -> 3 -> 2 -> 1 -> 2 -> 5 -> 6 -> 3 -> 0`
- **Screenshots (Phase 3):**

  **7. Dijkstra Shortest Paths & Distance Matrix (`python main.py --stage paths`)**  
  ![Dijkstra Shortest Paths](screenshots/07_dijkstra.png)

  **8. Nearest-Neighbor TSP Route & Road Path (`python main.py --stage route`)**  
  ![TSP Route](screenshots/08_tsp_route.png)

---

### Phase 4 — Performance Testing and Optimization

- **Correctness Verification (`test_planner.py`, `performance.py`):**
  - `python -m unittest -v` runs **9 unit tests** covering merge sort ordering, optimal 2D packing, empty/zero-capacity edge cases, 1D DP equivalence, Dijkstra vs. independent Floyd-Warshall verification, tour length, duplicate delivery points, unreachable destinations, and zero delivery stops.
  - `performance.py` cross-checks 2D DP against exhaustive brute-force search across 5 random trials (`PASS`) and verifies capacity, priority, stop coverage, and road-path consistency at every scale.
- **Scaling Benchmark Results (best of 3 runs via `perf_counter`, from `outputs/runtime_results.csv`):**

| Parcels | Nodes | Capacity | Merge Sort (ms) | Built-in Sort (ms) | DP 2D (ms) | DP 1D (ms) | Dijkstra (ms) | TSP (ms) | Status |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10 | 15 | 20 | 0.036 | 0.005 | 0.109 | 0.035 | 0.202 | 0.010 | PASS |
| 50 | 60 | 100 | 0.269 | 0.028 | 2.467 | 1.012 | 3.789 | 0.090 | PASS |
| 100 | 120 | 200 | 1.020 | 0.090 | 12.968 | 5.304 | 18.357 | 0.388 | PASS |
| 200 | 250 | 400 | 1.169 | 0.118 | 39.410 | 19.120 | 77.052 | 1.721 | PASS |
| 400 | 500 | 800 | 3.377 | 0.362 | 170.440 | 84.191 | 346.543 | 5.203 | PASS |

- **Complexity & Optimization Observations:**

| Algorithm | Time | Auxiliary Space | Optimization Notes |
|---|---|---|---|
| Merge sort | `O(n log n)` | `O(n)` | Predictable scaling; Python's C-compiled Timsort is faster in wall-clock time |
| 0/1 Knapsack (2D) | `O(nW)` | `O(nW)` | Needed for item backtracking; 1D DP cuts space to `O(W)` and roughly halves runtime |
| Dijkstra (depot + `k` stops) | `O((k+1)(V+E) log V)` | `O((k+1)V + E)` | Dominant bottleneck at 400 parcels (346.54 ms); target-limited stopping or A* could trim work |
| Nearest-neighbor TSP | `O(k²)` | `O(k)` | Fast greedy tour; adding 2-opt local search improves tour quality |

- **Screenshots (Phase 4):**

  **9. Unit Test Suite (`python -m unittest -v`)**  
  ![Correctness Tests](screenshots/09_correctness_tests.png)

  **10. Benchmark & Brute-Force Verification (`python performance.py`)**  
  ![Performance Testing](screenshots/10_performance_testing.png)

  **11. Runtime Scaling Chart (`outputs/runtime_chart.png`)**  
  ![Runtime Chart](screenshots/11_runtime_chart.png)

  **12. Algorithm Runtime Comparison at 400 Parcels (`outputs/comparison_chart.png`)**  
  ![Comparison Chart](screenshots/12_comparison_chart.png)

---

### Phase 5 — Final Report and Demonstration

- `main.py` integrates Phases 1–3 into a unified CLI demonstration (`python main.py`), producing the complete parcel summary, sorted order, DP table, optimal cargo (`16 / 16 kg`, priority `220`), Dijkstra matrix, and final tour (`39 units`).
- Complete written analysis is available in [`PROJECT_REPORT.md`](PROJECT_REPORT.md).
- **Screenshot (Phase 5):**

  **13. Complete End-to-End Execution (`python main.py`)**  
  ![Final Output](screenshots/13_final_output.png)

---

## Limitations & Future Improvements

- **Limitations:** Single vehicle and single trip; deadlines influence sorting order while knapsack maximizes priority score (deadlines are not hard constraints); nearest-neighbor TSP is an approximation and does not guarantee the globally shortest tour; unreachable stops raise an explicit error rather than re-selecting parcels.
- **Future Improvements:** 2-opt tour refinement, hard deadline constraints or time-window routing, multi-vehicle dispatch, and early-exit / target-limited Dijkstra searches.
