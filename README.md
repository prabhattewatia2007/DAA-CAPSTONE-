# Intelligent Courier Planning System

A self-contained Python capstone prototype combining parcel prioritization, 0/1 Knapsack dynamic programming, Dijkstra shortest paths, and a Nearest-Neighbor TSP route heuristic.

## Features
- Stable Merge Sort orders parcels by descending priority, then earliest deadline.
- 0/1 Knapsack chooses the highest-value parcel set under the vehicle weight capacity.
- Weighted undirected road graph is represented by adjacency dictionaries.
- Dijkstra finds shortest road paths between locations.
- Nearest Neighbor chooses the next closest unvisited customer using Dijkstra distances and returns to the depot.
- Benchmark script measures component runtimes for increasing input sizes.
- Includes sample CSV data, generated charts, sample output, and a report PDF.

## Requirements
- Python 3.10+
- No third-party packages are needed to run the core application.
- Install optional chart/report dependencies: `pip install -r requirements.txt`

## Run
From this directory:

```bash
python main.py
```

Benchmark:

```bash
python performance.py
```

The benchmark writes `outputs/runtime_results.csv`. To regenerate the charts, run:

```bash
python generate_charts.py
```

## Dataset formats
`datasets/parcels.csv` fields:
- `parcel_id`: unique parcel identifier
- `priority`: integer 1–5 (5 is highest)
- `deadline_minutes`: minutes remaining until delivery deadline
- `weight`: parcel weight in kg
- `value`: service value/importance score used by knapsack
- `destination`: delivery location node

`datasets/roads.csv` fields:
- `from`, `to`: graph node names
- `distance_km`: non-negative road distance in kilometres

## Algorithm design and complexity
| Component | Algorithm | Complexity |
|---|---|---|
| Prioritization | Merge Sort | O(n log n) time, O(n) auxiliary space |
| Packing | 0/1 Knapsack DP | O(nW) time and space |
| Individual shortest path | Dijkstra with binary heap | O((V+E) log V) |
| Overall route | Nearest Neighbor TSP heuristic with repeated Dijkstra | Approx. O(k(V+E) log V), for k delivery stops |

W is vehicle capacity in integer kg; V and E are graph vertices and edges; k is the number of distinct selected delivery points.

## Important assumptions and limitations
- All road edges are undirected and have non-negative distances.
- Parcel weight and capacity are whole-number kilograms in this prototype.
- Parcel `value` is a simple score, not currency.
- The knapsack objective maximizes total value. Priority/deadline ordering is used to make the candidate list transparent, but classic 0/1 Knapsack itself does not enforce deadlines. A production system should add time-window feasibility and service-time constraints.
- The Nearest-Neighbor TSP method is an approximation/heuristic. It is fast and understandable but does not guarantee the globally shortest tour.
- Multiple parcels for one destination create one customer stop.
- This is an educational simulation, not a live navigation or dispatch system.

## Project structure
```text
main.py                  integrated application
sorting.py               Merge Sort
knapsack.py              0/1 Knapsack
graph.py                 graph + Dijkstra
route_optimizer.py       Nearest-Neighbor TSP heuristic
performance.py           runtime benchmarks
generate_charts.py       chart regeneration
datasets/                sample parcel and road data
outputs/                 charts, CSV and demo result
screenshots/             sample console-output image
docs/                    report PDF and design notes
```

## Reproducibility
Benchmark data uses a fixed random seed. Timings vary by hardware, operating system, Python version, and system load. Run multiple trials for more reliable comparisons.
