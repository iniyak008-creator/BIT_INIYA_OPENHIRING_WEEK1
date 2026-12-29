# Day 3 — Variables, data types and input/output
Explain in your own words:
1. What is a variable?
   A variable is a named storage reference in Python that holds a value in memory so it can be read, updated, and reused throughout a program.
2. List the Python data types practised and give one example of each.
   - `int`: `25`
   - `float`: `82.5`
   - `str`: `"Python"`
   - `bool`: `True`
   - `list`: `[10, 20, 30]`
   - `tuple`: `(10, 20, 30)`
   - `set`: `{10, 20, 30}`
   - `dict`: `{"subject": "Python", "level": "Beginner"}`
3. Difference between `input()` and `print()`.
   `input()` reads text entered by the user from standard input and always returns a `str`, whereas `print()` displays values or formatted output to standard output.
4. What does `type()` return?
   `type(value)` returns the class/type object of `value` (for example `<class 'int'>`), and `type(value).__name__` returns its readable name such as `int` or `str`.
5. Record the actual output and any errors corrected.
   - Initial run of `input_output.py` failed with `SyntaxError: unterminated string literal (detected at line 3)` because `print("` spanned two lines with a raw newline. Fixed by changing it to `print("\nStudent information")`.
   - Replaced placeholder `"Your Name"` in `variables.py` with `"Iniya K"`.
   - Verified outputs: `variables.py` printed `Name: Iniya K`, `Department: Artificial Intelligence and Data Science`, `Year: Second Year`; `data_types.py` printed all 8 types; `input_output.py` accepted `Iniya K` and `Artificial Intelligence and Data Science` and printed both.
