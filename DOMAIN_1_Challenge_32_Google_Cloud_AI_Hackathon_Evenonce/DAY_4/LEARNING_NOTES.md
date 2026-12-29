# Day 4 — Conditional and loop exercises
For each of the five programs, record: purpose, input used, actual output, and one sentence explaining the condition/loop used.
- `even_odd.py`: Determines whether an integer is even or odd. Input: `24` -> Output: `Even`; Input: `15` -> Output: `Odd`. Uses a conditional ternary expression checking `n % 2 == 0`.
- `largest_of_three.py`: Finds the largest of three integers. Input: `18, 42, 27` -> Output: `Largest: 42`. Uses an `if / elif / else` conditional chain comparing `a`, `b`, and `c` with `>=` and `and`.
- `positive_negative_zero.py`: Classifies an integer as positive, negative, or zero. Inputs: `10` -> `Positive`; `-5` -> `Negative`; `0` -> `Zero`. Uses an `if / elif / else` branch checking `n > 0` and `n < 0`.
- `multiplication_table.py`: Prints the 1-to-10 multiplication table for an integer. Input: `7` -> Output: `7 x 1 = 7` through `7 x 10 = 70`. Uses a `for i in range(1, 11)` loop to iterate through multipliers 1 to 10.
- `sum_1_to_n.py`: Computes the sum of integers from 1 to `n` and rejects non-positive inputs. Input: `10` -> Output: `Sum: 55`; Input: `0` -> Output: `Please enter a positive integer.`. Uses an `if n < 1` guard condition combined with a `for value in range(1, n + 1)` accumulation loop.

Reflection: `even_odd.py` was the easiest because it uses a single modulo condition. `sum_1_to_n.py` required the most care because of input validation (`n < 1`) and ensuring `range(1, n + 1)` includes the upper bound `n`.
