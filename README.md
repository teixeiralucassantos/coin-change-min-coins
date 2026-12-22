# coin-change-min-coins

The coin change problem, built entirely from scratch: given a set
of coin denominations (unlimited supply of each) and a target
amount, finds the minimum number of coins needed to make exact
change, via dynamic programming.

## Decisions worth knowing

- **This deliberately does not use the common greedy "always take
  the largest coin that fits" shortcut**, because it is provably
  wrong for some coin systems. With denominations `[1, 3, 4]`,
  greedy making 6 picks 4+1+1 (3 coins), but 3+3 (2 coins) is
  actually optimal - confirmed directly in the demo. Greedy only
  works for "canonical" coin systems (like standard currency), and
  this implementation needs to work correctly for any set of
  denominations, so DP is the only safe choice.
- **The DP table tries every coin as a possible "last coin added"
  for every sub-amount**, building up from `table[0] = 0`. This
  guarantees every possible way a solution could have been
  assembled is considered, rather than committing early to a
  choice (as greedy does) that might turn out to be suboptimal.
- **`coins_used` reconstructs an actual combination by walking the
  table backward**: at each remaining amount, it looks for any coin
  whose removal leaves a sub-amount whose own optimal count is
  exactly one less than the current amount's - that coin must have
  been part of some optimal solution, so it's taken and the search
  continues on the smaller remainder.

## Usage

```python
from coin_change_min_coins import min_coins, coins_used

min_coins([1, 2, 5], 11)    # 3
coins_used([1, 2, 5], 11)   # [1, 5, 5]
```

## Tests

`pytest` (12 tests) plus an end-to-end demo: a standard cash-
register scenario, the motivating case where greedy gets the wrong
answer but DP doesn't, an unreachable amount correctly reported as
impossible, rejecting invalid input, and 200 random coin sets and
amounts all matching an exhaustive brute-force search.

- `test_many_random_coin_sets_match_a_brute_force_search` and the
  demo's larger-scale version are the strongest available
  correctness checks - exhaustive agreement with brute force
  confirms the DP's "try every last coin" transition genuinely
  finds the true minimum, not merely a plausible-looking one.

## Known limitations

- Assumes unlimited supply of every coin denomination; a variant
  with limited quantities of each coin would need a different (and
  more complex) DP formulation.
- The DP table is O(amount) in space and O(amount * len(coins)) in
  time, so this is efficient for realistic currency amounts but
  would use significant memory for a very large target amount.
