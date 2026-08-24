# Strawberry-app-analytics

## Reporting system performance (MSD-4)

This repository now includes a minimal reporting module at `/home/runner/work/Strawberry-app-analytics/Strawberry-app-analytics/src/reporting_system.py` that addresses the issue requirements:

- Standard report threshold: **<= 5 seconds**
- Complex report threshold: **<= 15 seconds**
- Clear user-facing error messages when generation fails
- Error logging and alert collection for slow/failed reports
- Loading state and estimated generation time in responses
- Feedback capture and a feedback form endpoint (`/reporting/feedback`)
- Load test helper for **100 concurrent users**

## Run focused tests

```bash
cd /home/runner/work/Strawberry-app-analytics/Strawberry-app-analytics
python -m unittest tests/test_reporting_system.py -v
```

## Troubleshooting report slowness

1. Check `error_message` in the generation response for threshold or failure details.
2. Review `ReportingSystem.alerts` for recent performance alerts.
3. Verify query complexity is set correctly (`standard` vs `complex`) so estimated times match expectations.
4. Use `run_load_test(concurrent_users=100)` to validate performance under expected load.
5. If repeated threshold alerts occur, inspect upstream data query latency and reduce query scope/joins.
