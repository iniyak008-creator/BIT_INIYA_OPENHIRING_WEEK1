# Day Completion Report — Domain 1 Day 2

- **Challenge:** Challenge 32 — Google Cloud AI Hackathon (Evenonce)
- **Day:** DAY_2 — Install Python, Jupyter, and Git and Verify Environment
- **Final Verification Status:** `COMPLETED`

## Task Description
Verify Python, pip, Jupyter, and Git installations, run `environment_check.py`, execute `jupyter_check.ipynb` using the verified `python3` kernel (`Python 3.12.10`), fill `LEARNING_NOTES.md`, and capture all 6 required screenshots.

## Required Files
- `environment_check.py` (pre-existing)
- `jupyter_check.ipynb` (pre-existing, executed and saved)
- `LEARNING_NOTES.md` (updated)
- `PROOF_CHECKLIST.md` (updated)
- `SCREENSHOTS/D2_01_python_version.png` (pre-existing, verified)
- `SCREENSHOTS/D2_02_pip_version.png` (pre-existing, verified)
- `SCREENSHOTS/D2_03_jupyter_version.png` (created)
- `SCREENSHOTS/D2_04_git_version.png` (created)
- `SCREENSHOTS/D2_05_notebook_execution.png` (created)
- `SCREENSHOTS/D2_06_environment_check_output.png` (created)

## Files Created
- `DAY_COMPLETION_REPORT.md`
- `SCREENSHOTS/D2_03_jupyter_version.png`
- `SCREENSHOTS/D2_04_git_version.png`
- `SCREENSHOTS/D2_05_notebook_execution.png`
- `SCREENSHOTS/D2_06_environment_check_output.png`

## Files Modified
- `jupyter_check.ipynb` (re-executed via `jupyter nbconvert --execute --inplace` on `python3` kernel)
- `LEARNING_NOTES.md` (populated verified versions and notebook outcome)
- `PROOF_CHECKLIST.md` (marked all 6 items `[x]`)

## Commands Executed & Actual Outputs

1. `python --version`: `Python 3.12.10` (Exit code: `0`)
2. `python -m pip --version`: `pip 25.0.1 from C:\Users\rpnis\AppData\Local\Programs\Python\Python312\Lib\site-packages\pip (python 3.12)` (Exit code: `0`)
3. `jupyter --version`: `IPython 9.19.1`, `ipykernel 7.4.0`, `jupyter_client 8.10.0`, `jupyter_core 5.9.1`, `jupyter_server 2.21.3`, `jupyterlab 4.7.0`, `nbclient 0.11.0`, `nbconvert 7.18.0`, `nbformat 5.11.1`, `notebook 7.7.0`, `traitlets 5.16.1` (Exit code: `0`)
4. `git --version`: `git version 2.55.0.windows.4` (Exit code: `0`)
5. `python environment_check.py`:
```text
PYTHON ENVIRONMENT CHECK
Python version: 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)]
Python executable: C:\Users\rpnis\AppData\Local\Programs\Python\Python312\python.exe
Operating system: Windows-11-10.0.26300-SP0
pip version: 25.0.1
Arithmetic test: 10 + 5 = 15
```
Exit code: `0`
6. `python -m jupyter nbconvert --to notebook --execute --inplace jupyter_check.ipynb`:
   Executed cleanly (`Exit code: 0`) with output `Jupyter kernel is running`, `Python: 3.12.10`, `2 + 3 = 5`, and validated against `nbformat` v4 (`4 cells`).

## Tests Performed
- Verified `python3` kernelspec maps to `C:\Users\rpnis\AppData\Local\Programs\Python\Python312`.
- Validated `jupyter_check.ipynb` with `nbformat.validate`.
- Visually verified all 6 required screenshots (plus existing `DAY_2_Python_Environment_Verification.png`).

## Errors Encountered & Fixes Applied
- VS Code Hot Exit previously held an unsaved dirty editor buffer in `environment_check.py`; reverted cleanly via `File: Revert File` and verified disk contents match original script.
- VS Code's Electron notebook webview displayed a blank/cached pane under GDI capture despite `Kernel successfully started` in VS Code logs; verified and captured live rendered notebook execution directly via `jupyter notebook` (`notebook 7.7.0`) in clean Guest browser mode so all markdown cells, code cell `[1]`, and output text are clearly visible.
- Sandboxed `jupyter kernelspec list` hit `PermissionError` on `AppData\Roaming\jupyter`; resolved inside sandbox via writable `JUPYTER_DATA_DIR`, `JUPYTER_CONFIG_DIR`, and `IPYTHONDIR`.

## Screenshot Filenames
- `D2_01_python_version.png`
- `D2_02_pip_version.png`
- `D2_03_jupyter_version.png`
- `D2_04_git_version.png`
- `D2_05_notebook_execution.png`
- `D2_06_environment_check_output.png`
- `DAY_2_Python_Environment_Verification.png` (pre-existing bonus overview)
