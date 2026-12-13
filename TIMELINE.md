# Timeline

All times are file-system times on the working machine (local time, UTC-5, 2026-12-13), read with `stat`.
There is no independent registration: no public timestamp, hash, signed log or version history from the working folder.
This was a local freeze, and its timing is author-reported. The times below are not proof of order. They are what the file system records.

| Local time | UTC | Event (file) |
|---|---|---|
| 08:41:21 | 13:41:21 | FREEZE.md created and last modified (birth time = modification time) |
| 08:41:40 | 13:41:40 | First StationXML written (raw/G.AIS/resp.xml) |
| 08:41:43 | 13:41:43 | First waveform file written (raw/G.AIS/2014-03-01.mseed, birth 08:41:42), 22 s after the FREEZE time |
| 08:41:56 | 13:41:56 | G.AIS 2014-03-08 (target day) file written |
| 09:12:11 | 14:12:11 | Station selection (stations_used.json) |
| 09:12:47 | 14:12:47 | Magnitude calibration (calib.json) |
| 09:13:10 | 14:13:10 | Null calibration and held-out check (null_result.json) |
| 09:13:24 | 14:13:24 | Positive control (posctrl_main_result.json) |
| 09:19:48 | 14:19:48 | Injection fit (inject_result.json) |
| 09:20:28 | 14:20:28 | Injection validation (validate_result.json) |
| 09:20:41 | 14:20:41 | Target result (target_result.json) |

Preprocessing, feature extraction, the per-station medians and MADs, and the coverage check already used data from 8 March (including the target hour), before the target statistic was computed. That was part of the design.
These times cannot rule out earlier runs. The first time the target statistic was formally scored is not the same as the first time the data were accessed.

Post-hoc work after referee R1 (2026-12-13, later the same day): the T-phase path-restriction sensitivity. After referee R2 (same day): the cutoff diagnostic, the taper check, and the rebuild checks. All are in FREEZE_AMENDMENTS.md section 3.
