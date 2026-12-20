# Deployment evidence (local substitute, Google Cloud not done)
*AI-generated draft (Claude), reviewed by the student.*

Google Cloud deployments were **not done**: the free trial ended and I chose not to enable paid billing. Neither the Cloud Run Job with Cloud Scheduler nor the VM with cron was deployed.

As a free local substitute I scheduled the same pipeline command with Windows Task Scheduler:
- `scheduler_config.txt`: the scheduled task settings (monthly, runs `run_scheduled.ps1`).
- `scheduled_run.log`: log of a run with its exit code (exit code 0 means ok, 1 means stopped).
- The first manual run failed with exit code 1 because Python could not write arrow characters to the log (Windows encoding); fixed with `PYTHONIOENCODING=utf-8` in `run_scheduled.ps1`.
- The task stayed in the Queued state when started with `schtasks /Run`, so the script was started by hand for the logged run.

A gated failure (exit code 1) is shown in the notebook and by `python demo_checkpoint.py`.