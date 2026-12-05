"""Nearest-neighbor TSP approximation using Dijkstra shortest-path distances."""
from __future__ import annotations
from graph import WeightedGraph

def nearest_neighbor_route(graph: WeightedGraph, depot: str, destinations: list[str]):
    """
    Greedy route: repeatedly visit the unvisited destination with the smallest
    shortest-path distance from the current location, then return to depot.
    This is a heuristic (not guaranteed optimal). All legs use Dijkstra paths.
    """
    remaining = set(destinations) - {depot}
    current, route, total, legs = depot, [depot], 0.0, []
    while remaining:
        distances, previous = graph.dijkstra(current)
        reachable = [(distances[node], node) for node in remaining if distances[node] != float("inf")]
        if not reachable:
            raise ValueError(f"Unreachable delivery points: {sorted(remaining)}")
        distance, nxt = min(reachable, key=lambda item: (item[0], item[1]))
        path = graph.reconstruct_path(nxt, previous)
        legs.append({"from": current, "to": nxt, "distance": distance, "path": path})
        total += distance
        route.extend(path[1:])
        current = nxt
        remaining.remove(nxt)
    if current != depot:
        distances, previous = graph.dijkstra(current)
        distance = distances[depot]
        if distance == float("inf"):
            raise ValueError("Depot is unreachable from final delivery point.")
        path = graph.reconstruct_path(depot, previous)
        legs.append({"from": current, "to": depot, "distance": distance, "path": path})
        total += distance
        route.extend(path[1:])
    return route, total, legs
