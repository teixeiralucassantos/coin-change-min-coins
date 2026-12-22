"""The coin change problem, built from scratch: given a set of coin
denominations and a target amount, finds the minimum number of
coins needed to make exact change (unlimited supply of each
denomination) via dynamic programming - not the common greedy
"always take the largest coin that fits" approach, which fails for
denomination sets that aren't "canonical" (e.g. [1, 3, 4] making 6:
greedy picks 4+1+1 = 3 coins, but 3+3 = 2 coins is actually
optimal)."""

from __future__ import annotations

__all__ = ["CoinChangeError", "min_coins", "coins_used"]


class CoinChangeError(ValueError):
    pass


def _validate(coins: list[int], amount: int) -> None:
    if amount < 0:
        raise CoinChangeError("amount must be non-negative")
    if not coins or any(c <= 0 for c in coins):
        raise CoinChangeError("coins must be a non-empty list of positive denominations")


def _build_table(coins: list[int], amount: int) -> list[float]:
    """`table[a]` is the minimum number of coins needed to make
    exactly `a`, or infinity if it's impossible. Built bottom-up:
    for every sub-amount, trying every coin that could have been
    the last one added (`table[a - coin] + 1`) considers every way
    a solution for `a` could have been built from a smaller already-
    solved sub-problem, which is what guarantees the true minimum is
    found rather than whatever a greedy largest-coin-first choice
    happens to produce."""
    table = [0.0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and table[a - coin] + 1 < table[a]:
                table[a] = table[a - coin] + 1
    return table


def min_coins(coins: list[int], amount: int) -> int:
    """The minimum number of coins from `coins` needed to make
    exactly `amount`, or -1 if no combination of coins can make
    that exact amount."""
    _validate(coins, amount)
    if amount == 0:
        return 0
    table = _build_table(coins, amount)
    result = table[amount]
    return -1 if result == float("inf") else int(result)


def coins_used(coins: list[int], amount: int) -> list[int] | None:
    """One actual multiset of coins achieving `min_coins` for
    `amount`, or `None` if no combination works. Reconstructed by
    walking the DP table backward: at each remaining amount, find
    any coin that was actually used to reach it optimally (one
    whose removal leaves a sub-amount whose own optimal count is
    exactly one less), then repeat for that smaller amount."""
    _validate(coins, amount)
    if amount == 0:
        return []

    table = _build_table(coins, amount)
    if table[amount] == float("inf"):
        return None

    result = []
    remaining = amount
    while remaining > 0:
        for coin in coins:
            if coin <= remaining and table[remaining - coin] == table[remaining] - 1:
                result.append(coin)
                remaining -= coin
                break
    return result
