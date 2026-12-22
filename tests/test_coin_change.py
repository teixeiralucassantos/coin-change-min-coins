import random

import pytest

from coin_change_min_coins import CoinChangeError, coins_used, min_coins


def _brute_force_min(coins, amount):
    if amount == 0:
        return 0
    best = [float("inf")]

    def recurse(remaining, count):
        if count >= best[0] or remaining < 0:
            return
        if remaining == 0:
            best[0] = count
            return
        for coin in coins:
            recurse(remaining - coin, count + 1)

    recurse(amount, 0)
    return -1 if best[0] == float("inf") else best[0]


class TestValidation:
    def test_a_negative_amount_raises(self):
        with pytest.raises(CoinChangeError):
            min_coins([1, 2], -1)

    def test_an_empty_coin_list_raises(self):
        with pytest.raises(CoinChangeError):
            min_coins([], 5)

    def test_a_non_positive_coin_denomination_raises(self):
        with pytest.raises(CoinChangeError):
            min_coins([1, -2], 5)


class TestMinCoins:
    def test_a_known_example(self):
        assert min_coins([1, 2, 5], 11) == 3

    def test_an_impossible_amount_returns_minus_one(self):
        assert min_coins([2], 3) == -1

    def test_an_amount_of_zero_needs_no_coins(self):
        assert min_coins([1], 0) == 0

    def test_greedy_largest_coin_first_would_get_this_one_wrong(self):
        """The whole reason this problem needs dynamic programming
        rather than a greedy approach: with denominations [1, 3, 4],
        greedy would pick 4+1+1 (3 coins) for amount 6, but 3+3 (2
        coins) is actually optimal."""
        assert min_coins([1, 3, 4], 6) == 2


class TestCoinsUsed:
    def test_returns_none_when_impossible(self):
        assert coins_used([2], 3) is None

    def test_zero_amount_needs_an_empty_list_of_coins(self):
        assert coins_used([1], 0) == []

    def test_the_returned_coins_sum_to_the_target_and_match_the_minimum_count(self):
        coins = [1, 2, 5]
        used = coins_used(coins, 11)
        assert sum(used) == 11
        assert len(used) == min_coins(coins, 11)
        assert all(c in coins for c in used)


class TestRandomStressAgainstBruteForce:
    def test_many_random_coin_sets_match_a_brute_force_search(self):
        """The core correctness property: across many random coin
        denominations and target amounts, the DP's reported minimum
        must match an exhaustive brute-force search over every way
        to combine coins - the only way to be confident the DP
        considers every possible last-coin choice, not just a
        greedy guess."""
        rng = random.Random(1)
        for _ in range(150):
            coins = list({rng.randint(1, 10) for _ in range(rng.randint(1, 4))})
            amount = rng.randint(0, 20)
            assert min_coins(coins, amount) == _brute_force_min(coins, amount)

    def test_coins_used_always_produces_a_valid_minimal_combination(self):
        rng = random.Random(2)
        for _ in range(150):
            coins = list({rng.randint(1, 10) for _ in range(rng.randint(1, 4))})
            amount = rng.randint(0, 20)
            count = min_coins(coins, amount)
            used = coins_used(coins, amount)
            if count == -1:
                assert used is None
            else:
                assert sum(used) == amount
                assert len(used) == count
                assert all(c in coins for c in used)
