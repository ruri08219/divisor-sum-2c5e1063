# divisor-sum-2c5e1063

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ruri08219/divisor-sum-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ruri08219/divisor-sum-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact divisor sum sigma(X) for up to 128 integers below 2^62, in pure
Python (standard library only): reads `/input/<id>.in`, writes one sum
per number to `/output/<id>.out`.

Powers of two are stripped with a lowbit; small prime factors below
10,000 are found by one gcd per block of primes (block products near
1,400 bits); the rest is judged by a deterministic Miller-Rabin test
(bases 2, 7, 61 below 4,759,123,141, the seven-base set proven below
2^64 above it), perfect squares fall to an integer square root, and
anything else is split with Pollard's rho (Brent's cycle search, a gcd
every 128 steps, restart on the next polynomial constant when a search
degenerates). Sigma is the product over prime powers of
1 + p + ... + p^e in exact integer arithmetic; repeated inputs are
cached.

Validated on 3,379 generated cases against sympy's divisor_sigma with
zero mismatches (hard semiprimes near 2^31, prime powers, strong
pseudoprimes, Carmichael numbers, 2^62 - 1, 2^62 - 57), and all four
kit examples reproduce byte for byte. A spec-sized worst-case batch
runs in about 280 ms cold, inside the 0.75 s cap.

## Run it

```sh
python3 -P -s main.py
```

(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` are honoured for local
grading.)

---

<sub>Entered on [make.fun](https://make.fun/?ref=e2sxs7f4&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
