"""AI-generated (Claude). Checkpoint demos: unknown format -> SchemaDriftError, and a failing quality gate."""
import pandas as pd
from src import config
from src.silver import process_rides_file

demo = config.ROOT / "demo"; demo.mkdir(exist_ok=True)

print("\n=== DEMO 1: a file with an unknown header ===")
fake = demo / "fake_2023.csv"; fake.write_text("foo,bar\n1,2\n", encoding="utf-8")
try:
    process_rides_file(fake)
except Exception as e:
    print(type(e).__name__ + ":", e)

print("\n=== DEMO 2: a failing quality gate (impossible member flag = 7) ===")
rides = max(config.BRONZE.joinpath("bixi", "2021").glob("*.csv"), key=lambda p: p.stat().st_size)
d = pd.read_csv(rides, nrows=1000)
col = [c for c in d.columns if "member" in c.lower()][0]
d.loc[0, col] = 7
bad = demo / "bad_gate_2021.csv"; d.to_csv(bad, index=False)
try:
    process_rides_file(bad)
except Exception as e:
    print(type(e).__name__ + ":", str(e)[:400])