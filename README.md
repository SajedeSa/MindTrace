# MindTrace

**Personal Decision Intelligence Lab**

MindTrace is a local-first productivity and decision-tracking application built with Python, Streamlit, and SQLite. It helps users organize tasks, document decisions, track focused work, and analyze patterns based on their recorded activity.

## Features

### 1. Task Management
- Create, edit, and delete tasks.
- Manage task status through Kanban and table views.
- Set task priorities, due dates, and estimated durations.
- Search, filter, and sort tasks.
- Track task completion statistics.

### 2. Decision Journal
- Record decisions, context, available options, and expected outcomes.
- Update existing decision records.
- Review decisions by recording actual outcomes and review notes.
- Track reviewed and pending decisions.

### 3. Focus Sessions
- Start independent or task-linked focus sessions.
- Monitor elapsed focus time with a live timer.
- Record interruptions.
- Add session notes.
- Review historical focus sessions and durations.
- Enforce at most one active session at the database level.

### 4. Insights
- Analyze task completion rates and task distributions.
- Review focus duration and interruption metrics.
- Track decision review statistics.
- Explore daily productivity trends.
- Compare activity across configurable time periods.

Insights are descriptive summaries of recorded data. They do not claim causal relationships unsupported by the available data.

## Interface

The shared dark interface uses a consistent visual system for navigation, metrics, forms, and data tables. The overview dashboard summarizes persisted activity and links the main modules in one workspace.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| SQLite | Local data persistence |
| Plotly | Interactive charts |
| Pandas | Data processing |
| Pytest | Automated testing |

## Project Structure

```text
MindTrace/
├── app.py
├── requirements.txt
├── README.md
├── data/
├── src/
│   ├── database.py
│   ├── services/
│   │   ├── task_service.py
│   │   ├── decision_service.py
│   │   ├── focus_service.py
│   │   └── insights_service.py
│   └── ui/
│       ├── components/
│       ├── task_page.py
│       ├── decision_page.py
│       ├── focus_page.py
│       ├── insights_page.py
│       ├── pages.py
│       └── theme.py
└── tests/
    ├── test_database.py
    ├── test_task_service.py
    ├── test_decision_service.py
    ├── test_focus_service.py
    └── test_insights_service.py
```

## Installation

### Requirements
- Python 3.10 or later
- pip

### Windows / PowerShell

Clone the repository:

```powershell
git clone https://github.com/SajedeSa/MindTrace.git
cd MindTrace
```

Create and activate a virtual environment:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the application:

```powershell
streamlit run app.py
```

## Running Tests

Run the complete test suite:

```powershell
python -m pytest -v
```

The current suite contains 37 test functions. Including the six parameterized cases for invalid analysis periods, pytest collects 42 test cases. Coverage includes database initialization and integrity, task management, decision management, focus sessions, and insights calculations.

## Data and Privacy

MindTrace uses SQLite for local data persistence.

The database file is stored at:

```text
data/mindtrace.db
```

The database file is excluded from Git. Application records remain local unless the user independently chooses to share or transfer them.

## Development Principles

- Modular separation between UI, services, and database access.
- Persistent data storage with SQLite.
- Automated testing of service-layer logic.
- Database-level protection for critical data invariants.
- Data-driven insights rather than unsupported assumptions.
- Local-first operation.

## Current Status

The core application modules are implemented:
- Task Management
- Decision Journal
- Focus Sessions
- Insights

The current development phase focuses on code quality, usability, documentation, and further validation.
