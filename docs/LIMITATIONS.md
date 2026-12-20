# Limitations
*AI-generated draft (Claude), reviewed by the student.*

## What was run
Real BIXI seasons 2021 (era_b), 2023 and 2024 (era_c) went through the pipeline into MongoDB Atlas, silver parquet and Neon. The course sample data (with its planted defects) was never available to me, so none of the planted-defect checks were run. Only defects that occur in the real files are counted in the cleaning log.

## What the pipeline changed in the real data
| Season | Rows in | Rows out | Removed |
|---|---|---|---|
| 2021 | 5,566,351 | 5,481,219 | 1.5 % |
| 2023 | 11,790,840 | 11,523,690 | 2.3 % |
| 2024 | 13,275,326 | 13,028,484 | 1.9 % |

The first 2023 run stopped at the quality gate because 91 rides had no start station. I added a cleaning rule that drops them and counts them as `missing_start_station`.

## What the marts cannot say
- **Member behaviour after 2021:** BIXI removed the member flag in 2022, so `member_share` is NULL for 2023 and 2024. Members and casual riders cannot be compared across the break.
- **Station history across 2022:** stations are keyed by code before 2022 and by name after. Only the drift report maps codes to names; the marts do not. A station time series breaks at 2022.
- **Volume trends between seasons:** the 2023 to 2024 drop in rides per day (about 43,650 to 35,597) is not like for like. The 2024 file covers all 366 days including winter, while 2023 covers 264 days. Compare the same months before drawing a conclusion.
- **Station mix:** PSI was major (0.35) for 2021 to 2023 and moderate (0.14) for 2023 to 2024. The network grew (808, then 927, then 1,066 stations), but name spelling differences between eras may add to the shift. I did not separate the two causes.
- **Weather:** one point for the whole city, fetched for April to November only. Winter days in 2024 have NULL weather.

## Technical limits
- The oldest era (`era_a`, 2014 to 2020) was run on real data for 2019 only (about 5.6 million rides, drift 2019 to 2021); the other years of that era were not run.
- Rides starting in the ambiguous fall-back hour (daylight saving) are dropped as unparseable; I did not check how many this affected in real data.
- Trips outside 1 to 120 minutes are excluded, so long rentals are invisible.
- There is no native ride id, so two rides with identical times and stations count as duplicates.
- Drift thresholds (PSI 0.10 and 0.25) are common rules of thumb, not tuned on this data.
- **Cloud deployment is not done.** Neither the Cloud Run Job with Cloud Scheduler nor the VM with cron was deployed, so scheduling was not demonstrated. The commands were never run on Google Cloud.

## Data to request from BIXI
Native ride id, stable station ids after 2022, bike type, the membership flag, dock capacity.
