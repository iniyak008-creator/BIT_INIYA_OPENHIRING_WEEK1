# Master Progress Report — BIT_INIYA_OPENHIRING_WEEK1

**Date:** 2026-12-29  
**Workspace:** `C:\Users\rpnis\OneDrive\Desktop\BIT_INIYA_OPENHIRING_WEEK1`  
**Student:** Iniya K (Register Number placeholder preserved in `REPORT_TEMPLATE.md` / `PROJECT_LOG.md` for official college submission)

---

## Overall Progress Summary

| Domain | Days Completed | Total Days | Tasks Completed | Partial Tasks (Local Complete) | Tasks Failed | Tasks Blocked | Verified Screenshots |
|---|---:|---:|---:|---:|---:|---:|---:|
| Domain 1 (`Challenge 32 — Evenonce`) | 5 / 5 local (Days 1–4 complete; Day 5 local complete / remote blocked) | 5 | 25 / 27 | 1 (`D1-D5-T5`) | 0 | 1 (`D1-D5-T4`) | 21 / 24 required (+ 1 bonus = 22) |
| Domain 2 (`Challenge 22 — Zoho`) | 5 / 5 local (Days 1–4 complete; Day 5 local complete / remote blocked) | 5 | 23 / 25 | 1 (`D2-D5-T5`) | 0 | 1 (`D2-D5-T4`) | 18 / 21 required |
| Domain 3 (`Challenge 41 — Deloitte`) | 5 / 5 complete | 5 | 15 / 15 | 0 | 0 | 0 | 20 / 20 required |
| Master Audit & Documentation | — | — | 4 / 4 | 0 | 0 | 0 | — |
| **TOTAL** | **15 / 15 Days processed** | **15** | **67 / 71** *(63/67 domain tasks + 4/4 audit)* | **2** | **0** | **2** | **59 / 65 required (60 total PNGs)** |

---

## Completed vs Pending / Blocked Tasks

### Completed
- All **27 Python scripts** across Domains 1, 2, and 3 syntax-checked (`py_compile`) and executed with verified outputs (exit code `0`).
- **Jupyter Notebook (`DOMAIN_1.../DAY_2/jupyter_check.ipynb`)** validated (`nbformat` v4, 4 cells), executed cleanly on `python3` kernel (`Python 3.12.10`), saved, and visually verified in live Jupyter Notebook UI (`D2_05_notebook_execution.png`).
- **Domain 3 Day 4 PowerShell practical** executed cleanly creating `cli_practice/sample.txt` (`My command-line practice`, 26 bytes) and verified via `directory_inspection.py`.
- All **15 `LEARNING_NOTES.md` / topic `.md` / `BASELINE_RESULTS.md` / `PROJECT_LOG.md`**, all **3 `REPORT_TEMPLATE.md`**, all **15 `PROOF_CHECKLIST.md`**, and all **15 `DAY_COMPLETION_REPORT.md`** files populated and verified.
- Local Git repositories initialized on branch `main` and committed cleanly in Domain 1 (`105c698`, `95f3b79`) and Domain 2 (`a65eb51`, `8ced985`).
- All **59 local required screenshots** (+ 1 bonus = `60` PNGs) validated as readable PNG images and visually inspected.

### Pending / Blocked (User Approval / Input Required)
1. **External GitHub Repositories & Push (`D1-D5-T4` and `D2-D5-T4` + 6 remote screenshots in `D1-D5-T5` / `D2-D5-T5`):**
   - Creating external GitHub repositories (`BIT-Challenge-32-Week1`, `BIT-Challenge-22-Week1`) and running `git push -u origin main` requires explicit user confirmation of the target GitHub account/URL and network/external-account execution approval (`gh` is blocked inside sandbox due to `AppData\Roaming\GitHub CLI\config.yml` permissions and target account ownership was not explicitly confirmed).
2. **Student Register Number:**
   - Official college Register Number is intentionally left as a placeholder in local `REPORT_TEMPLATE.md` and `PROJECT_LOG.md` for manual entry before college submission (and kept out of public GitHub commits per `GITHUB_STEPS.md`).

---

## Errors Encountered & Fixes Applied
1. **`DOMAIN_1.../DAY_3/input_output.py` `SyntaxError`:** Unescaped raw newline inside `print("` fixed to `print("\nStudent information")`.
2. **Placeholder `"Your Name"`:** Replaced in both Domain 1 and Domain 2 `DAY_3/variables.py` with `"Iniya K"`.
3. **Jupyter Notebook rendering in VS Code:** VS Code's notebook webview rendered blank under desktop capture; resolved via `nbconvert --execute --inplace` and capturing live rendered output in Jupyter Notebook (`notebook 7.7.0`).
4. **Screenshot framing & panel focus:** Captured full-resolution `1920x1020` VS Code / Jupyter views and re-captured initial shots (`D2_03`, `D2 D5_02`, `D3 D1_01`, `D3 D5_01`) where terminal output or panel layout needed cleanup.
5. **Master & Domain report counts reconciled:** Reconciled checklist counts (`27` Domain 1 tasks, `25` Domain 2 tasks, `15` Domain 3 tasks, `4` Audit tasks = `71` total) across all domain and master reports.
