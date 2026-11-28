# MindTrace

**Personal Decision Intelligence Lab** — a local-first app for recording tasks, decisions, and focus sessions, then analyzing patterns from the data.

## Current version

`v0.1.0` — foundation:
- Modular Streamlit application structure
- SQLite database schema for tasks, decisions, and focus sessions
- Dark interface shell and workspace navigation
- Initial database tests

## Tech stack

Python · Streamlit · SQLite · Plotly · Pandas · Pytest

## Run locally (Windows / VS Code)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run this once in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run tests

```powershell
pytest
```

## Data and privacy

The SQLite database is stored locally at `data/mindtrace.db` and is excluded from Git.

## Roadmap

- [x] Foundation: application structure, database, dark UI
- [ ] Task capture and task lifecycle
- [ ] Decision journal
- [ ] Focus session tracking
- [ ] Data analysis and visual insights
