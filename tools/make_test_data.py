"""AI-generated (Claude). Synthetic SMOKE-TEST data, NOT the course sample and NOT real BIXI data.
Run from the project root: python tools/make_test_data.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd

rng = np.random.default_rng(42)
B = Path("data/bronze/bixi"); W = Path("data/bronze/weather")
B.mkdir(parents=True, exist_ok=True); W.mkdir(parents=True, exist_ok=True)
st = pd.DataFrame({"code": [6001 + i for i in range(20)], "name": [f"Métro Test {i}" for i in range(20)],
                   "latitude": rng.uniform(45.45, 45.60, 20), "longitude": rng.uniform(-73.65, -73.52, 20)})
N = 5000
for year in (2021, 2023):
    start = pd.Timestamp(f"{year}-04-15") + pd.to_timedelta(rng.integers(0, 75 * 86400, N), unit="s")
    dur = rng.integers(120, 3000, N); end = start + pd.to_timedelta(dur, unit="s")
    a, b = rng.integers(0, 20, N), rng.integers(0, 20, N)
    if year == 2021:
        df = pd.DataFrame({"start_date": start.astype(str), "emplacement_pk_start": st.code.values[a],
                           "end_date": end.astype(str), "emplacement_pk_end": st.code.values[b].astype(float),
                           "duration_sec": dur, "is_member": rng.integers(0, 2, N)})
        df.loc[:99, "emplacement_pk_end"] = np.nan          # never docked (2%)
        df.loc[100:104, "duration_sec"] = 9000              # > 2 h
        st.rename(columns={"code": "pk"}).to_csv(B / "Stations_2021.csv", index=False)
    else:
        ms = lambda t: t.tz_localize("America/Toronto").tz_convert("UTC").tz_localize(None).values.astype("datetime64[ms]").astype("int64")
        cols = {}
        for side, i in (("START", a), ("END", b)):
            cols[f"{side}STATIONNAME"] = st.name.values[i]
            cols[f"{side}STATIONARRONDISSEMENT"] = "Test"
            cols[f"{side}STATIONLATITUDE"] = st.latitude.values[i]
            cols[f"{side}STATIONLONGITUDE"] = st.longitude.values[i]
        cols["STARTTIMEMS"] = ms(start); cols["ENDTIMEMS"] = ms(end)
        df = pd.DataFrame(cols)
        df.loc[:99, ["ENDSTATIONNAME", "ENDSTATIONLATITUDE", "ENDSTATIONLONGITUDE"]] = np.nan
        df.loc[100:104, "ENDTIMEMS"] = df.loc[100:104, "STARTTIMEMS"] - 60000   # ends before start
        df.loc[105:109, ["STARTSTATIONLATITUDE", "STARTSTATIONLONGITUDE"]] = 0.0
    df = pd.concat([df, df.iloc[200:250]])                   # re-export duplicates
    df.to_csv(B / f"rides_{year}.csv", index=False)
    for m in (4, 5, 6):
        t = pd.date_range(f"{year}-{m:02d}-01", periods=pd.Period(f"{year}-{m:02d}").days_in_month * 24, freq="h")
        n = len(t)
        h = {"time": t.strftime("%Y-%m-%dT%H:%M").tolist()}
        for k, lo, hi in (("temperature_2m", -2, 28), ("precipitation", 0, 2), ("rain", 0, 2), ("snowfall", 0, 0),
                          ("wind_speed_10m", 0, 35), ("relative_humidity_2m", 30, 95)):
            h[k] = rng.uniform(lo, hi, n).round(1).tolist()
        (W / f"open-meteo_{year}-{m:02d}.json").write_text(json.dumps({"hourly": h}))
