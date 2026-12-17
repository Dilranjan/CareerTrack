# Project Plan – CareerTrack

## Problem
Students and freshers track applications in scattered notes, messages and spreadsheets. This makes status and follow-ups difficult to manage.

## Objectives
Centralize opportunities, show progress, allow quick search and preserve useful application details.

## Requirements
Functional: create application, list applications, update status, delete, search, status summary and health check.
Non-functional: responsive interface, input validation, modular code, configurable database, no committed secrets.

## Technology
Python 3.10+, FastAPI, SQLAlchemy, Jinja2, HTML/CSS/JavaScript, SQLite default, optional MySQL, pytest.

## Timeline
Day 1 planning and requirements; Day 2 database and routes; Day 3 interface; Day 4 testing and fixes; Day 5 documentation and presentation.

## Acceptance criteria
A user can add an opportunity, view it, change its status, search it and delete it. Dashboard counts reflect current records.

## Risks
Database access: SQLite fallback. Invalid inputs: required-field and status validation. Secret leakage: environment variables and `.gitignore`. Deployment failures: verify on a real host before claiming completion.
