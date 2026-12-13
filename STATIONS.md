# Station and channel manifest

`code/stations.txt` lists the 17 stations used, with the channel actually used and the data service.
All are vertical components, response removed to ground velocity, decimated to 20 samples/s.

| Station | Channel used | Service | Note |
|---|---|---|---|
| G.AIS | 00.BHZ | EarthScope | |
| G.PAF | 00.BHZ | EarthScope | |
| G.RODM | 00.BHZ | EarthScope | |
| II.COCO | 10.BHZ (40 sps) | EarthScope | loc 00 returned no data; loc 10 used |
| AU.XMIS | BHZ | EarthScope | |
| II.DGAR | 00.BHZ | EarthScope | |
| IU.NWAO | 00.BHZ | EarthScope | 77.6% coverage over 1-15 March |
| AU.MUN | BHZ | EarthScope | |
| AU.RKGY | SHZ (40 sps) | EarthScope | HHZ returned no data; SHZ used |
| AU.BLDU | BHZ | EarthScope | |
| AU.KLBR | SHZ | EarthScope | short period |
| AU.MORW | BHZ | EarthScope | |
| AU.GIRL | BHZ | EarthScope | |
| IU.MBWA | 00.BHZ | EarthScope | |
| GE.CISI | BHZ | GEOFON | not served by EarthScope |
| GE.JAGI | BHZ | GEOFON | not served by EarthScope |
| IU.CASY | 00.BHZ | EarthScope | |

Candidates in FREEZE.md that were excluded:
| Station | Reason |
|---|---|
| S1.AUCAR | HHZ returned no data; BHZ is 10 sps, below the 20 sps needed for the 2-6 Hz band. |
| S1.AUBUS | Highly fragmented day files: 26 to 700 segments per day (median 221; 449 on 6 March). Preprocessing was killed by the machine's memory guard during day 6. It also has six gaps totalling 120 s in the target 2-hour block, which on its own fails the inclusion rule. |
| S1.AUALB | Failed the frozen inclusion rule: 98.6% coverage of 2014-03-08 00:00-02:00 (full coverage required; 83.0% overall). |

The selection step (`search.py select`) applies the coverage rule to processed data, after preprocessing. FREEZE.md said "before any processing". See FREEZE_AMENDMENTS.md.
