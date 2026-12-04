# Mini Courier Planner
## Design and Analysis of Algorithms — Capstone Project

**Student name:** [Enter your name]  
**Roll number:** [Enter roll number]  
**University / course:** [Enter official details]  
**Submission date:** [Enter date]

> Report draft: verify all code and results; replace screenshot placeholders with evidence from your own execution. Update the benchmark commentary/table if you rerun the tests. Disclose assistance as required by your course.

## 1. Introduction and problem statement

Courier companies must prioritize parcels according to delivery urgency, account for limited vehicle capacity, and plan the journey through a network of customer locations. This project combines fundamental DAA techniques into a single Python program that generates a sorted parcel list, an optimized loading plan and an approximate delivery tour.

## 2. Phase 1 — Problem design and planning

The parcel model contains a unique identifier, positive integer weight (kg), a non-negative priority score, deadline in days, and a destination node. A weighted undirected adjacency list represents the road network. Node 0 is the depot. The sample dataset contains eight parcels, seven locations and twelve roads; the vehicle carries at most 16 kg. All road weights are non-negative.

The algorithm pipeline is:

1. Merge sort arranges parcels by ascending deadline, breaking ties with higher priority.
2. 0/1 knapsack uses dynamic programming to find parcels of maximum combined priority within capacity.
3. Dijkstra computes shortest distances and paths from the depot and each chosen destination.
4. A nearest-neighbor TSP heuristic visits the closest unvisited delivery stop and returns to the depot.

| Algorithm | Why it was chosen | Time complexity |
|---|---|---|
| Merge sort | Stable, predictable divide-and-conquer sorting | O(n log n) |
| 0/1 knapsack DP | Packages are indivisible and vehicle capacity is limited | O(nW) |
| Dijkstra | Correct shortest paths with non-negative road weights | O((V+E) log V) per source on a simple graph |
| Nearest-neighbor TSP | Efficient approximate ordering without factorial enumeration | O(k²) after calculating distances |

*Insert Figures 1–2: parcel and graph design output, and pipeline diagram.*

## 3. Phase 2 — Package prioritization and box filling

Merge sort recursively splits the list, sorts each half, and merges by comparing the deadline and negative priority. Its output is:

C103 → C107 → C104 → C101 → C108 → C105 → C102 → C106.

For item i and capacity w, DP[i][w] stores the highest achievable combined priority using the first i parcels. The recurrence is:

- If the item does not fit: DP[i][w] = DP[i-1][w].
- Otherwise: DP[i][w] = max(DP[i-1][w], priority[i] + DP[i-1][w-weight[i]]).

The algorithm backtracks through the table to determine the chosen parcel IDs.

| Parcel | Weight (kg) | Priority |
|---|---:|---:|
| C103 | 3 | 55 |
| C107 | 4 | 50 |
| C101 | 4 | 45 |
| C108 | 3 | 40 |
| C105 | 2 | 30 |
| **Total** | **16** | **220** |

The maximum priority is 220 and the vehicle uses all 16 kg of capacity. Exhaustive search also confirms this value for the sample data.

*Insert Figures 3–5: sorted table, DP table, selected parcel list.*

## 4. Phase 3 — Route maker and graph processing

Dijkstra starts with the depot distance set to zero and every other distance set to infinity. A min-heap repeatedly supplies the next smallest tentative distance. Relaxation updates neighboring distances if a shorter route is found. Parent pointers reconstruct real road paths. The distance and parent maps are cached for each required stop.

| Destination node | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Shortest distance from depot | 0 | 5 | 8 | 4 | 9 | 13 | 13 |

The nearest-neighbor method begins at the depot, chooses the nearest unvisited selected destination, and repeats until all are visited. The final leg returns to the depot.

- Delivery order: 0 → 3 → 2 → 1 → 5 → 6 → 0
- Distance: 4 + 6 + 3 + 11 + 2 + 13 = 39 units
- Expanded road path: 0 → 3 → 2 → 1 → 2 → 5 → 6 → 3 → 0

Each required customer location appears once in the planned delivery order. The expanded path can revisit intermediary roads and locations. Nearest-neighbor is an approximation and does not guarantee an optimal TSP tour.

*Insert Figures 6–7: shortest paths and delivery route.*

## 5. Phase 4 — Performance testing and optimization

The benchmark script creates five reproducible datasets (10, 50, 100, 200 and 400 parcels) with connected road graphs of up to 500 nodes. It measures each major step using perf_counter, taking the best of three runs in milliseconds. The program also compares Python's built-in sort and a memory-efficient 1D knapsack with the manual algorithms.

Nine unit tests cover sorting, optimal packing, zero capacity, the optimized DP, independent Floyd-Warshall distance verification, route length, duplicate destinations, unreachable nodes and no delivery stops. Five additional random small cases compare knapsack with exhaustive search. Larger benchmarks verify selected parcel values, capacity, route coverage and physical route lengths. All tests pass in the included execution evidence.

Runtime measurements are in outputs/runtime_results.csv, with graphs in outputs/runtime_chart.png and outputs/comparison_chart.png. Insert a table from the same benchmark run used for screenshots.

- Merge sort scales in O(n log n), but the compiled built-in sort is often faster in practice.
- The 2D DP consumes O(nW) memory; a 1D array reduces memory to O(W), but this implementation does not reconstruct the selected items.
- Running Dijkstra from every needed stop adds significant cost. Caching parents avoids re-running Dijkstra during path reconstruction.
- Nearest-neighbor works quickly with precomputed distances, but may generate unnecessarily long tours.

Future improvements include 2-opt tour refinement, urgency-aware selection, deadline constraints, multiple vehicles and target-limited shortest-path searches.

*Insert Figures 8–11: unit tests, benchmark console, runtime chart, comparison chart.*

## 6. Phase 5 — Final demonstration

The main.py program joins the complete pipeline and outputs the sorted parcels, DP table, packing plan, shortest-path information and approximate delivery route. The sample case produces five selected parcels with weight 16 kg and combined priority 220, and a tour of length 39 units.

*Insert Figure 12: actual full demonstration output. Add your repository URL here after uploading.*

## 7. Limitations and conclusion

The system plans a single trip for a single vehicle. Deadlines influence parcel sorting; priority scores determine knapsack selection, so deadlines are not hard delivery guarantees. The nearest-neighbor route is an approximation. Disconnected delivery points are detected and reported rather than silently producing invalid routes.

The project demonstrates the practical integration of sorting, dynamic programming, shortest paths and greedy approximation. The included correctness checks and repeatable performance tests provide evidence that the algorithms operate as intended on the tested inputs.

## 8. How to run

Install Python 3.10+ and run the following in the project directory:
```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
python performance.py
```
