# Limitations
*AI-generated draft (Claude). Review, edit and keep this mark as your course requires.*

- No member flag from 2022, so member behaviour cannot be compared across the break.
- No native ride id: two rides with identical times and stations are treated as duplicates.
- Stations are keyed by code before 2022 and by name after. Only the drift report maps them; the marts do not, so station time series break at 2022.
- Pre-2022 rides in the ambiguous fall-back hour are dropped as unparseable.
- `--month` limits the weather fetch only; all ride files for the season are reprocessed.
- A bad file stops the run and stays flagged UNKNOWN until it is removed or its format registered.
- Trips outside 1 to 120 minutes are excluded, so long rentals are invisible.
- Weather is one point for the whole city.

**Data to request from BIXI:** native ride id, stable station ids, bike type, membership flag, dock capacity.
