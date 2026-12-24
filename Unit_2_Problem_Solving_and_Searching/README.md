# Unit 2: Problem Solving and Searching

All 6 practicals for **Unit 2** are implemented in **Standard SWI-Prolog (`.pl`)** and work directly in `swipl` or [SWISH Online](https://swish.swi-prolog.org/).

## Practicals Overview

| Practical | File | Topic | Run Demo Command |
|---|---|---|---|
| Practical 7 | `practical_07_greedy_best_first_search.pl` | Informed Greedy Best-First Search guided by `h(n)` | `swipl -q -s practical_07_greedy_best_first_search.pl -g run_demo -t halt` |
| Practical 8 | `practical_08_a_star_search.pl` | Optimal A\* Search using `f(n) = g(n) + h(n)` | `swipl -q -s practical_08_a_star_search.pl -g run_demo -t halt` |
| Practical 9 | `practical_09_hill_climbing.pl` | Steepest-Ascent Hill Climbing for numerical optimization | `swipl -q -s practical_09_hill_climbing.pl -g run_demo -t halt` |
| Practical 10 | `practical_10_simulated_annealing.pl` | Simulated Annealing escaping local optima vs. plain Hill Climbing | `swipl -q -s practical_10_simulated_annealing.pl -g run_demo -t halt` |
| Practical 11 | `practical_11_map_coloring_csp.pl` | Australia Map-Coloring Constraint Satisfaction Problem (CSP) | `swipl -q -s practical_11_map_coloring_csp.pl -g run_demo -t halt` |
| Practical 12 | `practical_12_n_queens_csp.pl` | N-Queens CSP solved with permutation & diagonal backtracking | `swipl -q -s practical_12_n_queens_csp.pl -g run_demo -t halt` |

## Key Comparisons Demonstrated
- **Practical 7 vs. Practical 8 (Greedy BFS vs. A\*):** On the same weighted cyclic graph, Greedy Best-First Search follows smaller heuristic estimates to `[s, b, f, g]` (`Cost = 12`), whereas A\* balances `g(n) + h(n)` to find the true optimal path `[s, a, d, g]` (`Cost = 9`).
- **Practical 9 vs. Practical 10 (Hill Climbing vs. Simulated Annealing):** Plain Hill Climbing converges cleanly on unimodal functions (`f(x) = -(x-5)^2 + 25` at `x = 5`), but stalls at local peak `x ≈ 1.0` (`f ≈ 10`) on the multi-modal objective where Simulated Annealing escapes to the global optimum `x ≈ 6.0` (`f ≈ 20`).
- **Practicals 11 & 12 (CSP Backtracking):** Enumerates all 18 valid 3-colorings of Australia's states and solves both 4-Queens (`[2, 4, 1, 3]`, `[3, 1, 4, 2]`) and all 92 solutions of 8-Queens.
