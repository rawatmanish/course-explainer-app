# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

A virtualenv lives at `venv/` (gitignored). Activate with `source venv/bin/activate`, or call `venv/bin/python` directly.

```bash
uv pip install -r requirements.txt            # install deps (Flask, gunicorn, python-dotenv)
python src/app.py                             # dev server with debug=True at http://127.0.0.1:5000
python -m unittest discover -s tests          # run all tests
python -m unittest discover -s tests -p test_app.py -k test_index   # run a single test
```

There is no linter or formatter configured.

## Architecture

Small Flask app; everything lives in `src/` and is imported as top-level modules (no package, no `__init__.py`):

- `src/app.py` creates the `Flask` app and registers routes with `app.add_url_rule(...)` rather than decorators. The view functions live in `src/views.py`. Endpoint names (`index`, `course`) are what templates use in `url_for(...)`.
- Because `app.py` does `from views import ...`, the app only imports when `src/` is on `sys.path`. Run it as `python src/app.py`. `tests/test_app.py` inserts `src/` into `sys.path` before `from app import app` and uses `app.test_client()`.
- `src/models.py` defines a plain `Course` class and an in-memory `courses` list. There is no database. `views.course` looks up a course by its 1-based ID (`courses[course_id - 1]`) and returns 404 for unknown IDs.
- Templates in `src/templates/`: `layout.html` is meant to be the base template (`{% block content %}`), `course.html` extends it, and `index.html` uses `{% include %}` instead.

## Current state / known issues

The `starter-template` branch is mid-construction, so expect these:

- `course.html` loops over `course.topics`, but `Course` has no `topics` attribute, so the "Topics Covered" list always renders empty.
- `layout.html` has stray CSS and `...existing code...` placeholder text pasted into its `<body>`.
- `index.html` hardcodes links for course IDs 1 to 3 and doesn't read from `models.courses`.
- The tests assert on literal page text ("Welcome to the Course Explainer", "Course Details"). Keep those strings when you edit templates, or update the tests to match.

## Running Tests
WHen code changes , run the unit tests with following
```bash
# Run all tests
python -m unittest discover -s tests