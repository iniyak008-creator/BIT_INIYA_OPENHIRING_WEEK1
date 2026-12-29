# Day 2 — Environment verification
Record actual versions and outcomes:
- Python version: Python 3.12.10 (`C:\Users\rpnis\AppData\Local\Programs\Python\Python312\python.exe`)
- pip version: pip 25.0.1 (`C:\Users\rpnis\AppData\Local\Programs\Python\Python312\Lib\site-packages\pip`)
- Jupyter Notebook version: `notebook 7.7.0`, `jupyterlab 4.7.0`, `ipykernel 7.4.0`, `IPython 9.19.1`, `nbconvert 7.18.0`, `nbclient 0.11.0`, `jupyter_core 5.9.1`, `jupyter_server 2.21.3`
- Git version: git version 2.55.0.windows.4
- VS Code version (optional supporting detail): 1.151.1 (`5333c1dd678257d8b3d71cbd683e0923ad2d3d0d`, x64)
- Jupyter notebook opened and executed? What output appeared? Yes (`jupyter_check.ipynb` executed cleanly using the `python3` kernel on Python 3.12.10). Actual output:
  - `Jupyter kernel is running`
  - `Python: 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)]`
  - `Python executable: C:\Users\rpnis\AppData\Local\Programs\Python\Python312\python.exe`
  - `Operating system: Windows-11-10.0.26300-SP0`
  - `2 + 3 = 5`
- Any installation or environment issue and how it was resolved: Both Python 3.12.10 and Python 3.15.3 are installed on the machine; `.vscode/settings.json` explicitly configures `C:\Users\rpnis\AppData\Local\Programs\Python\Python312\python.exe` so Jupyter and scripts use Python 3.12.10 consistently. Inside restricted sandbox runs, `AppData\Roaming\jupyter` was blocked by Windows permissions and resolved by redirecting `JUPYTER_DATA_DIR`, `JUPYTER_CONFIG_DIR`, and `IPYTHONDIR` to writable paths.
