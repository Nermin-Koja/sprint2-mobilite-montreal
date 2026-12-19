"""AI-generated (Claude). Builds notebooks/pipeline_walkthrough.ipynb (reads results already in Atlas/Neon)."""
import nbformat as nbf
c = []
md = lambda s: c.append(nbf.v4.new_markdown_cell(s))
code = lambda s: c.append(nbf.v4.new_code_cell(s.strip()))

md("# Sprint 2 pipeline walkthrough: BIXI + weather\n**Name:** Nermin Koja · 420-977-VA\n\n*AI-generated draft (Claude), reviewed and run by the student.* Data: BIXI Montréal open data (CC BY 4.0), Open-Meteo (CC BY 4.0). No personal data.\n\nThe pipeline already ran on real seasons from the command line. This notebook shows the evidence for each layer from MongoDB Atlas and Neon.")
code('''
import os, sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd(); os.chdir(ROOT); sys.path.insert(0, str(ROOT))
from src import config
from src.storage import bronze_db, gold_engine, qualify
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30)
def q(sql): return pd.read_sql(sql, gold_engine())
db = bronze_db()
''')
md("## 1 · Bronze: manifest, raw weather, run log")
code('''
man = pd.DataFrame(db["file_manifest"].find({}))
man["sha256"] = man["sha256"].str[:12]
display(man[["file_name", "kind", "schema_era", "size_bytes", "sha256", "processed", "rows_in", "rows_out"]])
''')
code('''
# re-registering a file is a no-op
from src.bronze import register_file
row = man[man["kind"] == "rides"].iloc[0]
before = db["file_manifest"].count_documents({})
register_file(ROOT / row["path"], "rides")
print("manifest documents before / after re-registering:", before, db["file_manifest"].count_documents({}))
w = db["weather_raw"].find_one({})
print({k: w[k] for k in w if k in ("year", "month", "n_hours", "variables", "source")})
''')
md("## 2 · Schema registry: three eras, one unknown")
code('''
print(man.groupby("schema_era")["file_name"].apply(list).to_string())
from src.schema_registry import detect_era
try:
    detect_era(["foo", "bar"])
except Exception as e:
    print("\\n" + type(e).__name__ + ":", e)
''')
md("| Era | Seasons | Stations | Missing fields |\n|---|---|---|---|\n| era_a | 2014–2020 | codes + station file | coordinates joined from the station file |\n| era_b | 2021 | emplacement_pk + station file | coordinates joined |\n| era_c | 2022+ | names + coordinates | duration derived, member flag NULL, no station id |")
md("## 3 · Silver: cleaning log, gates and weather")
code('''
logs = {d["file"]: {**d["cleaning_log"], "warnings": "; ".join(d["warnings"]) or "none"} for d in db["dq_results"].find({"stage": "silver"})}
display(pd.DataFrame(logs).T)
''')
code('''
wl = [{k: v for k, v in d.items() if k != "_id"} for d in db["dq_results"].find({"stage": "silver_weather"})]
display(pd.DataFrame(wl).head(12))
parts = sorted(p.relative_to(ROOT).as_posix() for p in (config.SILVER / "rides").rglob("*.parquet"))
print(len(parts), "parquet partitions, e.g.", parts[0], "...", parts[-1])
''')
code('''
# failing gate on purpose: an impossible member flag (7) in a copy of 1000 real 2021 rows
from src.silver import process_rides_file
rides = max((config.BRONZE / "bixi" / "2021").glob("*.csv"), key=lambda p: p.stat().st_size)
d = pd.read_csv(rides, nrows=1000); col = [x for x in d.columns if "member" in x.lower()][0]; d.loc[0, col] = 7
demo = ROOT / "demo"; demo.mkdir(exist_ok=True); d.to_csv(demo / "bad_gate_2021.csv", index=False)
try:
    process_rides_file(demo / "bad_gate_2021.csv")
except Exception as e:
    print(type(e).__name__ + ":", str(e)[:300])
''')
md("## 4 · Gold marts and idempotency")
code('''
tables = ["gold.daily_rides", "gold.hourly_profile", "gold.station_day", "gold.weather_daily"]
count = lambda: {t: int(q(f"select count(*) n from {qualify(t)}").n[0]) for t in tables}
from src.gold import load_gold
season = int(q(f"select min(substr(cast(date as text), 1, 4)) y from {qualify('gold.daily_rides')}").y[0])
b = count(); load_gold([season]); a = count()
print("re-loading season", season, "from silver")
display(pd.DataFrame({"before": b, "after": a}))
''')
code('''
print("member_share by era (non-null days / days):")
display(q(f"select schema_era, count(member_share) as days_with_share, count(*) as days from {qualify('gold.daily_rides')} group by schema_era"))
daily = q(f"select date, rides, temp_mean_c from {qualify('gold.daily_rides')} order by date"); daily["date"] = pd.to_datetime(daily["date"])
daily.plot(x="date", y=["rides", "temp_mean_c"], subplots=True, figsize=(11, 5)); plt.show()
q(f"select season, hour, share from {qualify('gold.hourly_profile')}").pivot(index="hour", columns="season", values="share").plot(title="Share of rides by hour", figsize=(9, 3)); plt.show()
''')
code('''
# days without any ride inside each season (outages)
daily["season"] = daily["date"].dt.year
for s, g in daily.groupby("season"):
    miss = pd.date_range(g["date"].min(), g["date"].max()).difference(g["date"])
    print(s, "days with no rides:", [str(x.date()) for x in miss] or "none")
''')
md("## 5 · Drift reports")
code('''
rep = q(f"select * from {qualify('ops.drift_report')}")
rep = rep.sort_values("computed_at", ascending=False).drop_duplicates(["ref_season", "cur_season", "metric"])
for (a, b), g in rep.groupby(["ref_season", "cur_season"]):
    print(f"--- {a} -> {b}"); display(g.drop(columns=["computed_at", "ref_season", "cur_season"]).reset_index(drop=True))
''')
code('''
for s in sorted(p.name for p in (config.SILVER / "rides").glob("season=*"))[:3]:
    months = sorted((config.SILVER / "rides" / s).glob("month=*")); f = months[len(months) // 2]
    dd = pd.concat(pd.read_parquet(x, columns=["duration_sec"]) for x in f.glob("*.parquet"))
    plt.hist(dd["duration_sec"].dropna() / 60, bins=40, density=True, histtype="step", label=s)
plt.xlabel("duration (min)"); plt.title("Trip duration, one mid-season month per season"); plt.legend(); plt.show()
''')
md("**Reading the reports.** A change of schema era or a vanished field (member flag) is a *source* change: the data engineer acts. Shifts in duration, hour or weekday with the same schema are *behaviour*: the analyst acts. PSI below 0.10 is stable, 0.10 to 0.25 moderate, above 0.25 major (common rule of thumb). *Add your own interpretation of your results here.*")
md("## 6 · Run log and orchestration")
code('''
runs = pd.DataFrame(db["pipeline_runs"].find({}))
print(runs.tail(10)[[c for c in ["step", "status", "at", "seconds", "error"] if c in runs.columns]].to_string())
''')
md("One command per season: `python -m src.run_pipeline --season YYYY` (exit 0 ok, 1 stopped). Cloud deployment (Cloud Run Job + Scheduler, VM + cron) is **not done yet**; see `docs/LIMITATIONS.md`.\n\nArchitecture and decisions: `docs/design_decisions.md`.")
nb = nbf.v4.new_notebook(); nb.cells = c
Path = __import__("pathlib").Path
Path("notebooks").mkdir(exist_ok=True); nbf.write(nb, "notebooks/pipeline_walkthrough.ipynb"); print("notebook written")
