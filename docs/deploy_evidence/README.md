# Deployment (commands not yet run)
*AI-generated draft (Claude). Review, edit and keep this mark as your course requires.*

Follow `docs/deploy_guide.md`, with these corrections.

Path A crontab (uses last month's year, so January works):
```
15 6 1 * * cd $HOME/REPO && .venv/bin/python -m src.run_pipeline --season $(date -d "last month" +\%Y) --month $(date -d "last month" +\%m) >> data/logs/cron.log 2>&1
```
Months with no BIXI season (December to March) will exit 1; schedule months 5-12 (`15 6 1 5-12 *`) to avoid false alerts.

Path B: the job reads bronze files from GCS_BUCKET, so grant its service account `roles/storage.objectViewer` and `roles/secretmanager.secretAccessor`; grant the scheduler's account `roles/run.invoker`. Use `--args="--sample"` for the first test. A job with fixed `--season/--month` repeats that month every time.

## Comparison (fill in from your own runs)
| | VM + cron | Cloud Run Job |
|---|---|---|
| Manual steps | | |
| Redeploy time | | |
| Idle cost | | |
| Where secrets live | | |
| How failure shows | | |
| Effect of a host upgrade | | |

## Evidence to add, per path
Scheduler config, one ok log, one gated-failure log, row counts before and after a rerun.
