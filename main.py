"""Integrated Intelligent Courier Planning System."""
from __future__ import annotations
import csv, json, time
from pathlib import Path
from sorting import merge_sort
from knapsack import select_parcels
from graph import WeightedGraph
from route_optimizer import nearest_neighbor_route

ROOT = Path(__file__).resolve().parent

def read_parcels(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def read_graph(path):
    graph = WeightedGraph()
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            graph.add_road(row["from"], row["to"], float(row["distance_km"]))
    return graph

def run_demo():
    parcels = read_parcels(ROOT/"datasets"/"parcels.csv")
    graph = read_graph(ROOT/"datasets"/"roads.csv")
    depot = "Depot"
    capacity = 18

    t0 = time.perf_counter()
    ordered = merge_sort(parcels)
    sort_time = (time.perf_counter()-t0)*1000

    t0 = time.perf_counter()
    selected, total_value, dp = select_parcels(ordered, capacity)
    dp_time = (time.perf_counter()-t0)*1000

    destinations = sorted({p["destination"] for p in selected})
    t0 = time.perf_counter()
    route, distance, legs = nearest_neighbor_route(graph, depot, destinations)
    route_time = (time.perf_counter()-t0)*1000

    print("\\n=== INTELLIGENT COURIER PLANNING SYSTEM ===")
    print(f"Vehicle capacity: {capacity} kg")
    print("\\n1) PARCELS SORTED BY PRIORITY / DEADLINE")
    for p in ordered:
        print(f"  {p['parcel_id']:>4} | priority {p['priority']} | deadline {p['deadline_minutes']} min | "
              f"{p['weight']} kg | value {p['value']} | {p['destination']}")
    print("\\n2) OPTIMAL 0/1 KNAPSACK PACKING PLAN")
    for p in selected:
        print(f"  {p['parcel_id']} -> {p['destination']} ({p['weight']} kg, value {p['value']})")
    print(f"Total weight: {sum(int(p['weight']) for p in selected)} / {capacity} kg")
    print(f"Total selected value: {total_value}")
    print("\\n3) DELIVERY ROUTE (Nearest Neighbor + Dijkstra shortest-path legs)")
    print(" -> ".join(route))
    print(f"Total route distance: {distance:.2f} km")
    for leg in legs:
        print(f"  {leg['from']} to {leg['to']}: {leg['distance']:.2f} km via {' -> '.join(leg['path'])}")
    print("\\n4) COMPONENT RUNTIMES (single demo run)")
    print(f"  Merge Sort: {sort_time:.4f} ms")
    print(f"  Knapsack DP: {dp_time:.4f} ms")
    print(f"  Route planning: {route_time:.4f} ms")

    output = {
        "vehicle_capacity_kg": capacity,
        "selected_parcels": selected,
        "total_value": total_value,
        "total_weight_kg": sum(int(p["weight"]) for p in selected),
        "route": route, "route_distance_km": distance, "legs": legs,
        "runtime_ms": {"merge_sort": sort_time, "knapsack_dp": dp_time, "route_planning": route_time}
    }
    (ROOT/"outputs").mkdir(exist_ok=True)
    with open(ROOT/"outputs"/"demo_result.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
    print("\\nSaved detailed result to outputs/demo_result.json")

if __name__ == "__main__":
    run_demo()
