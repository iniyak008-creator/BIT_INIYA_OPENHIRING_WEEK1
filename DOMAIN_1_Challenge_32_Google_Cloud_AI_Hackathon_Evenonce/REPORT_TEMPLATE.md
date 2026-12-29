# Week 1 Learning Report — Challenge 32 — Google Cloud AI Hackathon

- Organizer: Evenonce
- Domain: 1 — AI & Data Intelligence
- Student name: Iniya K
- Register number: [Enter official Register Number before final college submission — keep out of public GitHub repo]
- Department / year: Artificial Intelligence and Data Science / Second Year
- Week: 1 (Days 1–5)
- Submission date: 2026-12-29

## Mandatory weekly task
Create a GitHub repository and record baseline results. Local Git repository initialized on branch `main`, baseline results documented in `DAY_5/BASELINE_RESULTS.md`, and local Git evidence captured; remote GitHub repository creation and `git push` are marked `BLOCKED` pending explicit user approval for external GitHub account operations.

## Day-wise activities and outcomes
| Day | Activity completed | Actual outcome / learning | Proof filenames |
|---|---|---|---|
| Day 1 | Python, logic, and data literacy baseline scripts and learning log | Verified `baseline_assessment.py` (`a+b=17`), `logic_baseline.py` (`14 is even`), and `data_literacy_baseline.py` (`Count: 5, Total: 420, Mean: 84.0`) | `D1_01_baseline_code_and_run.png`, `D1_02_logic_test_code_and_output.png`, `D1_03_data_literacy_code_and_output.png`, `D1_04_learning_log.png` |
| Day 2 | Python, pip, Jupyter, and Git verification; notebook execution | Verified Python `3.12.10`, pip `25.0.1`, Jupyter (`notebook 7.7.0`, `ipykernel 7.4.0`), Git `2.55.0.windows.4`; executed `environment_check.py` and `jupyter_check.ipynb` (`2 + 3 = 5`) | `D2_01_python_version.png`, `D2_02_pip_version.png`, `D2_03_jupyter_version.png`, `D2_04_git_version.png`, `D2_05_notebook_execution.png`, `D2_06_environment_check_output.png`, `DAY_2_Python_Environment_Verification.png` |
| Day 3 | Variables, 8 data types, and interactive I/O | Fixed `SyntaxError` in `input_output.py`, personalized `variables.py`, verified all 8 types in `data_types.py` | `D3_01_variables_code_output.png`, `D3_02_data_types_code_output.png`, `D3_03_input_output_code_output.png` |
| Day 4 | Five conditional and loop exercises | Executed and verified `even_odd.py`, `largest_of_three.py`, `positive_negative_zero.py`, `multiplication_table.py`, and `sum_1_to_n.py` including edge cases | `D4_01_even_odd.png`, `D4_02_largest_of_three.png`, `D4_03_positive_negative_zero.png`, `D4_04_multiplication_table.png`, `D4_05_sum_1_to_n.png` |
| Day 5 | Baseline results summary and Git repository setup | Completed `DAY_5/BASELINE_RESULTS.md`; initialized local Git repo on `main` and committed Week 1 work (remote push pending user approval) | `D5_02_git_status.png`, `D5_03_git_commit_log.png`, `D5_06_baseline_results_report.png` (Remote proofs `D5_01`, `D5_04`, `D5_05` BLOCKED pending approval) |

## Tools used
- Visual Studio Code `1.151.1`
- Python `3.12.10` and `pip 25.0.1`
- Jupyter (`notebook 7.7.0`, `jupyterlab 4.7.0`, `ipykernel 7.4.0`, `nbconvert 7.18.0`, `nbformat 5.11.1`)
- Git `2.55.0.windows.4`

## Challenges and resolutions
- **`DAY_3/input_output.py` `SyntaxError`:** Line 3 contained a raw newline inside a string literal (`print("`); replaced with `print("\nStudent information")` and verified exit code `0`.
- **Multiple Python versions (`3.12.10` and `3.15.3`):** Confirmed `.vscode/settings.json` targets Python `3.12.10` so terminal scripts and Jupyter `python3` kernel run on the same interpreter.
- **Notebook rendering in VS Code:** VS Code's Electron notebook pane displayed blank under desktop capture despite active kernel execution; verified live rendering and output in Jupyter Notebook UI (`D2_05_notebook_execution.png`).

## Learning reflection
Week 1 built practical fluency in Python fundamentals (types, I/O, conditionals, loops), Jupyter notebook execution, debugging syntax errors, and local Git version control.

## Repository / project log
- GitHub repository URL (where applicable): `BLOCKED — Pending user approval / repository URL`
- Commit ID (where applicable): Local branch `main` commit recorded in `DAY_5/SCREENSHOTS/D5_03_git_commit_log.png`
- Project log path (where applicable): `DAY_5/BASELINE_RESULTS.md`

## Evidence index
- Code: `DAY_1/*.py`, `DAY_2/environment_check.py`, `DAY_2/jupyter_check.ipynb`, `DAY_3/*.py`, `DAY_4/*.py`
- Notes & Reports: `DAY_1..4/LEARNING_NOTES.md`, `DAY_5/BASELINE_RESULTS.md`, `DAY_1..5/PROOF_CHECKLIST.md`, `DAY_1..5/DAY_COMPLETION_REPORT.md`
- Screenshots: `DAY_1/SCREENSHOTS/D1_01`–`D1_04`, `DAY_2/SCREENSHOTS/D2_01`–`D2_06` & `DAY_2_Python_Environment_Verification.png`, `DAY_3/SCREENSHOTS/D3_01`–`D3_03`, `DAY_4/SCREENSHOTS/D4_01`–`D4_05`, `DAY_5/SCREENSHOTS/D5_02`, `D5_03`, `D5_06`

## Declaration
I confirm that the activities and results described above are based on work I completed and evidence I captured.
