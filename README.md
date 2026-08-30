# Strawberry-app-analytics
Strawberry app analytics

## MSD-4 reporting performance improvements

Issue: https://sk-demo-site.atlassian.net/browse/MSD-4

This repository includes a minimal reporting module at
`/home/runner/work/Strawberry-app-analytics/Strawberry-app-analytics/src/reporting_system.py`
with:

- Standard query threshold: `<= 5s`
- Complex query threshold: `<= 15s`
- Clear error messages for generation failures
- Error logging and in-memory alerts for support analysis
- Loading + estimated timing metadata in report responses
- Feedback capture and a feedback form endpoint (`/reporting/feedback`)
- A concurrent load test helper for 100 users

## Run focused tests

```bash
cd /home/runner/work/Strawberry-app-analytics/Strawberry-app-analytics
python -m unittest tests/test_reporting_system.py -v
```

## Troubleshooting report slowness

1. Check `error_message` in failed responses.
2. Check `ReportingSystem.alerts` for slow/failed report alerts.
3. Verify query complexity is set correctly (`standard` vs `complex`).
4. Run `run_load_test(concurrent_users=100)` to validate performance behavior.
