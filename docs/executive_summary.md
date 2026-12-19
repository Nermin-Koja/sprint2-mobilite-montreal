# Executive summary for the mobility director
*AI-generated draft (Claude), reviewed by the student.*

**Delivered each month.** Clean daily ride counts and durations joined with the day's weather, the hourly pattern of use by season, and departures and arrivals per station per day. Analysts query one database instead of three incompatible BIXI file formats.

**Watched automatically.** A change in the format of BIXI's files stops the update with a clear message instead of loading bad data. Quality checks stop the update when values are impossible. Each new season is compared with the previous one for trip length, hour of day, weekday, station use and ride volume.

**What the first three seasons show.** About 5.5 million rides in 2021, 11.5 million in 2023 and 13.0 million in 2024 were processed (1.5 to 2.3 percent removed as invalid). Typical trips stay about 10 to 11 minutes and the evening peak stays at 17:00 every year. Station use shifted noticeably: the network grew from about 800 to over 1,000 stations. Rides per day cannot be compared between years yet, because the files cover different periods.

**What it cannot answer yet.** How members and occasional riders differ since 2022, because BIXI stopped publishing the membership flag. How one station evolved across 2022, because stations were identified by code before and by name after. Anything about individual bikes or bike types.

**Data to request from BIXI.** A native ride id, stable station ids after 2022, the bike type, the membership flag, and dock capacity.

**Status.** The monthly run works from the command line. Automatic scheduling on Google Cloud is not yet in place.