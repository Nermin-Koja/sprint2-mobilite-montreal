# Architecture and design decisions
*AI-generated draft (Claude). Review, edit and keep this mark as your course requires.*

```mermaid
flowchart LR
  S1[BIXI season files] --> B[Bronze: files/GCS + MongoDB]
  S2[Open-Meteo API] --> B
  B --> V[Silver: parquet by season/month + gates]
  V --> G[Gold: Neon PostgreSQL]
  G --> C[Analysts, dashboards, ML]
  SCH[Cron on VM / Cloud Scheduler + Cloud Run Job] --> B
  V --> M[Monitoring: run log, DQ results, drift report]
```

| Decision | Rejected alternative | Why |
|---|---|---|
| Ride rows in parquet, not MongoDB | Rides as documents | Columnar files are compact and fast to scan; the Atlas free tier is 512 MB |
| MongoDB for manifests, raw JSON, logs | PostgreSQL for everything | Their shape varies and is stored as received |
| Delete-insert by season/month | Append, or row upsert | Reruns give the same counts and removed rows disappear |
| Stop on unknown header | Skip the file | A skipped file leaves marts silently incomplete |
| member_share is NULL from 2022 | Store 0 | 0 would claim that nobody was a member |
