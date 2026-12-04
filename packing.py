"""Phase 2: 0/1 knapsack with a DP table and backtracking."""


def select_parcels(parcels, capacity):
    """Return maximum priority, chosen parcels and the complete DP table."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if parcel.weight <= w:
                take = parcel.priority + dp[i - 1][w - parcel.weight]
                dp[i][w] = max(dp[i][w], take)

    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            parcel = parcels[i - 1]
            chosen.append(parcel)
            w -= parcel.weight

    return dp[n][capacity], list(reversed(chosen)), dp


def max_priority_1d(parcels, capacity):
    """Memory-efficient DP, for value-only performance comparison."""
    dp = [0] * (capacity + 1)
    for parcel in parcels:
        for w in range(capacity, parcel.weight - 1, -1):
            dp[w] = max(dp[w], parcel.priority + dp[w - parcel.weight])
    return dp[capacity]


def print_dp(parcels, table, capacity):
    print(f"{'Parcel':<8}" + "".join(f"{w:>4}" for w in range(capacity + 1)))
    for i, row in enumerate(table):
        label = "None" if i == 0 else parcels[i - 1].id
        print(f"{label:<8}" + "".join(f"{v:>4}" for v in row))
