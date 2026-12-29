# Day Completion Report — Domain 1 Day 3

- **Challenge:** Challenge 32 — Google Cloud AI Hackathon (Evenonce)
- **Day:** DAY_3 — Variables, Data Types, and Input/Output
- **Final Verification Status:** `COMPLETED`

## Task Description
Personalize and verify `variables.py`, run `data_types.py`, fix any bugs in `input_output.py` and verify interactive execution, fill `LEARNING_NOTES.md`, and capture all 3 screenshots.

## Required Files
- `variables.py`
- `data_types.py`
- `input_output.py`
- `LEARNING_NOTES.md`
- `PROOF_CHECKLIST.md`
- `SCREENSHOTS/D3_01_variables_code_output.png`
- `SCREENSHOTS/D3_02_data_types_code_output.png`
- `SCREENSHOTS/D3_03_input_output_code_output.png`

## Files Created
- `DAY_COMPLETION_REPORT.md`
- `SCREENSHOTS/D3_01_variables_code_output.png`
- `SCREENSHOTS/D3_02_data_types_code_output.png`
- `SCREENSHOTS/D3_03_input_output_code_output.png`

## Files Modified
- `variables.py` (replaced placeholder `"Your Name"` with `"Iniya K"`)
- `input_output.py` (fixed `SyntaxError` on line 3 by replacing raw newline inside `print("...")` with `\n`)
- `LEARNING_NOTES.md` (recorded definitions, examples, actual outputs, and bug fix)
- `PROOF_CHECKLIST.md` (marked all 3 items `[x]`)

## Commands Executed & Actual Outputs

1. `python variables.py`:
```text
Name: Iniya K
Department: Artificial Intelligence and Data Science
Year: Second Year
```
Exit code: `0`

2. `python data_types.py`:
```text
int = 25 | type: int
float = 82.5 | type: float
str = Python | type: str
bool = True | type: bool
list = [10, 20, 30] | type: list
tuple = (10, 20, 30) | type: tuple
set = {10, 20, 30} | type: set
dict = {'subject': 'Python', 'level': 'Beginner'} | type: dict
```
Exit code: `0`

3. `python input_output.py` (initial failing run -> after fix with inputs `Iniya K`, `Artificial Intelligence and Data Science`):
```text
Enter your name: Iniya K
Enter your course: Artificial Intelligence and Data Science

Student information
Name: Iniya K
Course: Artificial Intelligence and Data Science
```
Exit code: `0`

## Tests Performed
- Verified initial failure of `input_output.py` (`SyntaxError: unterminated string literal (detected at line 3)`), fixed it, and re-tested interactively in VS Code terminal.
- Visually inspected all 3 captured screenshots in `DAY_3/SCREENSHOTS/`.

## Errors Encountered & Fixes Applied
- `input_output.py` line 3–4 had an unescaped newline inside double quotes; fixed to `print("\nStudent information")`.
- `variables.py` contained `"Your Name"`; updated to `"Iniya K"`.

## Screenshot Filenames
- `D3_01_variables_code_output.png`
- `D3_02_data_types_code_output.png`
- `D3_03_input_output_code_output.png`
