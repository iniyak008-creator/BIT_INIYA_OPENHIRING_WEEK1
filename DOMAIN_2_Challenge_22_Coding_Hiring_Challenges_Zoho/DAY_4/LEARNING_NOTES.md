# Day 4 — Five conditional and loop exercises
For each file, record the input, actual output, concept used and one test with an edge case:
1. `even_odd.py`: Input `18` -> `Even`; edge/odd case `11` -> `Odd` (also `0` -> `Even`). Uses ternary conditional with modulo `% 2 == 0`.
2. `largest_number.py`: Input `14, 29, 21` -> `Largest: 29` (edge case equal values e.g. `5, 5, 5` -> `Largest: 5`). Uses built-in `max(a, b, c)` comparison.
3. `multiplication_table.py`: Input `6` -> prints `6 x 1 = 6` through `6 x 10 = 60` (edge case `0` -> all products `0`). Uses a `for i in range(1, 11)` loop and f-strings.
4. `sum_of_numbers.py`: Input count `3` and numbers `10`, `20.5`, `14.5` -> `Sum: 45.0` (edge case `n = 0` -> `Sum: 0`). Uses `for index in range(1, n + 1)` with `float(input(...))` accumulator.
5. `factorial.py`: Input `5` -> `Factorial: 120`; edge cases `0` -> `Factorial: 1`, `-2` -> `Factorial is not defined for negative integers`. Uses conditional guard `if n < 0` and multiplicative `for` loop.

Debugging/reflection: All five exercises ran cleanly on the first pass. Testing negative (`-2`) and zero (`0`) inputs on `factorial.py` confirmed the guard branch prevents invalid factorial computation.
