# Mobilité Montréal: BIXI + weather pipeline (Sprint 2)
*AI-generated draft (Claude), reviewed by the student. Course: 420-977-VA, Vanier College.*

Monthly batch pipeline: bronze (raw files and API JSON, MongoDB Atlas) -> silver (validated parquet) -> gold (PostgreSQL marts on Neon). Loads are idempotent (delete-insert by season and month), quality gates stop the run, and a drift report compares seasons.

**Author / contributions:** Nermin Koja (edit this line if you worked in a pair and add the contribution table)

## Run from a fresh clone
    python -m venv .venv
    .venv\Scripts\Activate.ps1          (Windows; on Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    copy .env.example .env              (then fill MONGODB_URI and DATABASE_URL)
    psql "$DATABASE_URL" -f sql/schema.sql
    python -m src.download_bixi --seasons 2021 2023 2024
    python -m src.run_pipeline --season 2021
    python -m src.run_pipeline --season 2023 --drift 2021 2023
    python -m src.run_pipeline --season 2024 --drift 2023 2024
    pytest -q
    python demo_checkpoint.py
    jupyter nbconvert --to notebook --execute --inplace notebooks/pipeline_walkthrough.ipynb

Exit code 0 means ok, 1 means the run was stopped by a schema change or a failed quality gate. If MONGODB_URI or DATABASE_URL is empty the pipeline uses local fallbacks; if one is set but unreachable the run stops. A real season takes 8 to 30 minutes.

## Where to look
- docs/design_decisions.md: architecture diagram and design decisions
- docs/LIMITATIONS.md: what the marts cannot say
- docs/executive_summary.md: one page for the mobility director
- notebooks/pipeline_walkthrough.ipynb: evidence for each layer, executed
- docs/deploy_evidence/: Google Cloud deployment notes (deployment not done yet)

## Status
Real seasons 2019, 2021, 2023 and 2024 were processed into Atlas, silver and Neon, with drift reports 2019 to 2021, 2021 to 2023 and 2023 to 2024. The two Google Cloud deployments (Cloud Run Job with Cloud Scheduler, and VM with cron) are not done.

## Privacy (Law 25)
BIXI open data and the weather data contain no personal data. If rides carried a user id, I would collect only what is needed, pseudonymise it before silver, restrict access, set a retention period, publish only aggregates and run a privacy impact assessment.

## Sources
BIXI Montréal open data (CC BY 4.0) and Open-Meteo (CC BY 4.0).

## AI use
Claude wrote or changed: the fixes listed in changes.diff, src/gcs.py, tools/, build_notebook.py, demo_checkpoint.py, conftest.py, the notebook and the documents in docs/ marked as drafts.