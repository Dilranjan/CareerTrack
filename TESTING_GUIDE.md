# Testing Guide

Install dependencies using `pip install -r requirements.txt`, then run `pytest -q`.

Included automated checks:
- `/health` returns HTTP 200 and JSON status `ok`.
- Dashboard returns HTTP 200 and renders CareerTrack.

Manual acceptance checks:
1. Add a company and role and verify they appear.
2. Change status to Interview and verify it persists.
3. Search by company or role.
4. Delete an entry and verify it disappears.
5. Submit empty required fields and confirm validation.

Tests are prepared, not represented as executed. Record actual results after running them.
