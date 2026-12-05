# Design Notes

## Problem statement
A courier has a vehicle with limited carrying capacity, a depot, a set of parcels, and a road network connecting delivery locations. The system must prioritize the parcels, choose a valuable feasible subset, and produce an efficient visit sequence.

## Pipeline
1. Read parcel and road CSV files.
2. Sort parcels by priority descending, deadline ascending.
3. Run 0/1 Knapsack with vehicle capacity.
4. Extract unique destinations for selected parcels.
5. Use Dijkstra to calculate shortest road paths from the current stop.
6. Apply nearest-neighbor selection until all destinations are visited; return to depot.
7. Record runtime and export machine-readable results.

## Data model
Parcel = (parcel_id, priority, deadline_minutes, weight, value, destination).
Road = (from_node, to_node, distance_km).
Graph = adjacency map: node -> {neighbor: distance}.

## Validation
- Dijkstra rejects negative weights.
- Knapsack never exceeds capacity.
- Route planner raises a clear error for disconnected required destinations.
- CSV inputs are supplied with consistent node names.
