# Drift interpretation
*AI-generated draft (Claude), reviewed by the student.*

Thresholds: PSI below 0.10 is stable, 0.10 to 0.25 moderate, above 0.25 major (common rules of thumb, not tuned on this data). A schema change or a vanished field is a source change; a shift with the same schema is behaviour.

## 2021 to 2023 (across the 2022 break)
| Signal | Result | Kind | Who acts |
|---|---|---|---|
| Schema | era_b to era_c, changed | Source change | Data engineer: the adapter handles it, document the new format |
| Member flag | available share 1.00 to 0.00, broken | Source change | Data engineer: ask BIXI for the flag; analysts cannot compare members after 2021 |
| Trip duration | PSI 0.001, median 10.8 to 10.6 min | Behaviour | None: stable |
| Hour of day | PSI 0.011, peak hour 17 to 17 | Behaviour | None: stable |
| Weekday | PSI 0.001, weekend share 0.28 to 0.27 | Behaviour | None: stable |
| Station mix | PSI 0.35, major, 808 to 927 stations | Mixed | Analyst: network growth is real, but station names changed format too, so check name matching before trusting this |
| Rides per day | 24,802 to 43,650 | Behaviour | Analyst: strong growth; check the files cover the same months first |

## 2023 to 2024 (inside the new format)
| Signal | Result | Kind | Who acts |
|---|---|---|---|
| Schema | era_c to era_c, same | None | None |
| Member flag | absent in both | Source limit | Data engineer: still missing |
| Trip duration | PSI 0.0004, median 10.6 to 10.5 min | Behaviour | None: stable |
| Hour of day | PSI 0.003, peak hour 17 to 17 | Behaviour | None: stable |
| Weekday | PSI 0.001 | Behaviour | None: stable |
| Station mix | PSI 0.14, moderate, 927 to 1,066 stations | Behaviour | Analyst: the network kept growing; check which stations are new |
| Rides per day | 43,650 to 35,597 | Not comparable | Analyst: do not read this as a drop; 2024 covers all 366 days including winter, 2023 only 264 days |

## Conclusion
The big break is the 2022 format change: one adapter and a NULL member flag solve the technical part. Riding behaviour itself (duration, hour, weekday) is very stable across all three seasons. The two signals that need a human decision are station mix (naming and network growth) and ride volume (different coverage between files).