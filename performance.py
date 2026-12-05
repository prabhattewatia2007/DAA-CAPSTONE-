"""Repeatable runtime benchmarking for sorting, knapsack, Dijkstra and route heuristic."""
from __future__ import annotations
import random, time
from sorting import merge_sort
from knapsack import select_parcels
from graph import WeightedGraph
from route_optimizer import nearest_neighbor_route

def benchmark(repeats: int = 3):
    rng = random.Random(17)
    rows = []
    for size in (20, 100, 300, 600):
        parcels = [{
            "parcel_id": f"P{i}", "priority": rng.randint(1, 5),
            "deadline_minutes": rng.randint(10, 600),
            "weight": rng.randint(1, 10), "value": rng.randint(10, 100)
        } for i in range(size)]
        t0 = time.perf_counter()
        for _ in range(repeats): merge_sort(parcels)
        sort_ms = (time.perf_counter()-t0) * 1000 / repeats

        capacity = max(20, size * 3)
        # DP capacity is intentionally capped for a practical benchmark.
        t0 = time.perf_counter()
        for _ in range(repeats): select_parcels(parcels, min(capacity, 1200))
        dp_ms = (time.perf_counter()-t0) * 1000 / repeats

        # Sparse connected graph with size nodes; ring plus a few shortcuts.
        g = WeightedGraph()
        nodes = [f"L{i}" for i in range(max(5, min(size, 80)))]
        for node in nodes: g.add_location(node)
        for i in range(len(nodes)):
            g.add_road(nodes[i], nodes[(i+1) % len(nodes)], rng.randint(1, 20))
            if len(nodes) > 5: g.add_road(nodes[i], nodes[(i+3) % len(nodes)], rng.randint(3, 30))
        t0 = time.perf_counter()
        for _ in range(repeats): g.dijkstra(nodes[0])
        dijkstra_ms = (time.perf_counter()-t0) * 1000 / repeats

        destinations = nodes[1:min(11, len(nodes))]
        t0 = time.perf_counter()
        for _ in range(repeats): nearest_neighbor_route(g, nodes[0], destinations)
        route_ms = (time.perf_counter()-t0) * 1000 / repeats
        rows.append({"size": size, "merge_sort_ms": sort_ms, "knapsack_ms": dp_ms,
                     "dijkstra_ms": dijkstra_ms, "nearest_neighbor_ms": route_ms})
    return rows

if __name__ == "__main__":
    import csv
    results = benchmark()
    from pathlib import Path
    out = Path(__file__).resolve().parent / "outputs" / "runtime_results.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader(); writer.writerows(results)
    print(f"Saved {out}")
    for row in results: print(row)
