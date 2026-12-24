# Unit 1: Introduction to AI and Intelligent Agents

All 6 practicals for **Unit 1** are implemented in **Standard SWI-Prolog (`.pl`)** and work directly in `swipl` or [SWISH Online](https://swish.swi-prolog.org/).

## Practicals Overview

| Practical | File | Topic | Run Demo Command |
|---|---|---|---|
| Practical 1 | `practical_01_knowledge_base.pl` | Student-Course & Likes Knowledge Base (`Domains`, `Predicates`, `Clauses`, `Goals`) | `swipl -q -s practical_01_knowledge_base.pl -g run_demo -t halt` |
| Practical 2 | `practical_02_arithmetic_recursion.pl` | Basic arithmetic, recursive Factorial, and Fibonacci series | `swipl -q -s practical_02_arithmetic_recursion.pl -g run_demo -t halt` |
| Practical 3 | `practical_03_list_operations.pl` | List `my_append/3`, `my_reverse/2`, `my_member/2`, and `my_length/2` | `swipl -q -s practical_03_list_operations.pl -g run_demo -t halt` |
| Practical 4 | `practical_04_timetable_kb.pl` | College Timetable KB querying faculty, subjects, and free classrooms | `swipl -q -s practical_04_timetable_kb.pl -g run_demo -t halt` |
| Practical 5 | `practical_05_student_classification.pl` | Rule-based Student Classification (`topper`, `average`, `fail`) | `swipl -q -s practical_05_student_classification.pl -g run_demo -t halt` |
| Practical 6 | `practical_06_bfs_shortest_path.pl` | Breadth-First Search (BFS) shortest hop path on a cyclic graph | `swipl -q -s practical_06_bfs_shortest_path.pl -g run_demo -t halt` |

## Running Interactively in SWI-Prolog / SWISH

Load any file and run `run_demo.` or individual queries listed in the file header comments:

```prolog
?- run_demo.
```

### Expected Highlights
- **Practical 1:** Lists `aarav`'s courses (`[cs101, cs102]`), classmates (`[diya, rohan]`), and shared interests.
- **Practical 2:** Computes `6! = 720` and first 8 Fibonacci numbers `[0, 1, 1, 2, 3, 5, 8, 13]`.
- **Practical 3:** Demonstrates custom list concatenation, O(N) accumulator reversal, membership search, and length calculation.
- **Practical 4:** Queries Dr. Sharma's teaching slots, Room 101 allocations, and unoccupied classrooms for a given day/slot.
- **Practical 5:** Separates student records into `topper` (`>= 80`), `average` (`40..79`), and `fail` (`< 40`).
- **Practical 6:** Finds shortest paths (`[a, b, d, g]` and `[d, g, f]`) without looping on cycles.
