"""Weighted undirected graph and Dijkstra shortest paths."""
from __future__ import annotations
import heapq
from math import inf

class WeightedGraph:
    def __init__(self):
        self.adj: dict[str, dict[str, float]] = {}

    def add_location(self, name: str):
        self.adj.setdefault(name, {})

    def add_road(self, a: str, b: str, distance: float):
        if distance < 0:
            raise ValueError("Dijkstra requires non-negative edge weights.")
        self.add_location(a); self.add_location(b)
        self.adj[a][b] = float(distance)
        self.adj[b][a] = float(distance)

    def dijkstra(self, source: str) -> tuple[dict[str, float], dict[str, str | None]]:
        if source not in self.adj:
            raise KeyError(f"Unknown source location: {source}")
        distances = {node: inf for node in self.adj}
        previous = {node: None for node in self.adj}
        distances[source] = 0
        heap = [(0, source)]
        while heap:
            dist, node = heapq.heappop(heap)
            if dist != distances[node]:
                continue
            for neighbor, weight in self.adj[node].items():
                candidate = dist + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = node
                    heapq.heappush(heap, (candidate, neighbor))
        return distances, previous

    @staticmethod
    def reconstruct_path(target: str, previous: dict[str, str | None]) -> list[str]:
        path, node = [], target
        while node is not None:
            path.append(node); node = previous[node]
        return list(reversed(path))
