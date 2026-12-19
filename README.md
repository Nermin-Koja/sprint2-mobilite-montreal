# Mobilité Montréal: BIXI + weather pipeline (Sprint 2)
*AI-generated draft (Claude). Review, edit and keep this mark as your course requires.*

Monthly batch pipeline: bronze (raw files, MongoDB) → silver (validated parquet) → gold (PostgreSQL).

**Team / contributions:** _fill in_

## Run from a fresh clone
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # add MONGODB_URI and DATABASE_URL
unzip sprint2_sample_data.zip -d data/
psql "$DATABASE_URL" -f sql/schema.sql
python -m src.run_pipeline --sample --drift 2021 2023
pytest -q
```
Real data: `python -m src.download_bixi --seasons 2021 2023 2024`, then `python -m src.run_pipeline --season YYYY` for each, then `--drift 2021 2023` and `--drift 2023 2024` (run drift after all seasons are in silver).

Exit code 0 = ok, 1 = stopped. Empty connection strings use local JSONL/SQLite; a set but unreachable one stops the run.

## Privacy and sources
The data holds no personal data. If rides carried a user id (Law 25): collect only what is needed, pseudonymise it before silver, restrict access, set a retention period, publish only aggregates and do a privacy impact assessment.

Sources: BIXI Montréal open data (CC BY 4.0) and Open-Meteo (CC BY 4.0).

## AI use
Claude wrote or changed: the fixes listed in `changes.diff`, `src/gcs.py`, `tools/`, `conftest.py`, the notebook and the documents in `docs/` marked as drafts.
