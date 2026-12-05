"""0/1 Knapsack dynamic programming for parcel selection."""
from __future__ import annotations

def select_parcels(parcels: list[dict], capacity: int) -> tuple[list[dict], int, list[list[int]]]:
    """
    Maximize total parcel value within weight capacity.
    Each parcel may be selected at most once.
    Returns selected parcels, maximum value, and DP table.
    Complexity: O(n * capacity) time and space.
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, start=1):
        weight, value = int(parcel["weight"]), int(parcel["value"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if weight <= cap:
                dp[i][cap] = max(dp[i][cap], value + dp[i-1][cap-weight])
    selected, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            selected.append(parcels[i-1])
            cap -= int(parcels[i-1]["weight"])
    selected.reverse()
    return selected, dp[n][capacity], dp
