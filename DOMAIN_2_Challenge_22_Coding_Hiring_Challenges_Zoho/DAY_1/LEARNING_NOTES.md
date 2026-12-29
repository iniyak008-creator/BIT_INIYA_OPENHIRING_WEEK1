# Day 1 — Programming and logic baseline
- Programming language / tools used: Python 3.12.10 in Visual Studio Code (`1.151.1`)
- Concepts tested: User input (`input`), type conversion (`int`), arithmetic operations (`+`, `-`, `*`), comparisons (`>`, `==`), conditionals (`if` / `elif` / `else`), and modulo divisibility (`% 3`, `% 5`).
- Input values and actual outputs:
  - `programming_baseline.py` with inputs `25`, `10`: `Addition: 35`, `Subtraction: 15`, `Multiplication: 250`, `First number is greater`.
  - `logic_baseline.py` with inputs `15`, `9`, `10`, `7`: `15` -> `Divisible by both 3 and 5`; `9` -> `Divisible by 3 only`; `10` -> `Divisible by 5 only`; `7` -> `Not divisible by 3 or 5`.
- Problems solved independently: Verified two-integer arithmetic & comparison script and multi-branch divisibility logic script across all 4 decision branches.
- Topics needing more practice: Edge-case input handling (`ValueError` on non-integer input), time complexity, and algorithmic problem solving for Zoho coding rounds.
- Baseline score (only if an actual assessment produced one): N/A (practical verification scripts; all test branches passed 100%).
- Reflection: Practiced reading integer inputs, writing clean `if / elif / else` branches ordered from most specific (`% 3 == 0 and % 5 == 0`) to general, and validating all paths in the terminal.
