# Manifest

Every file in this release, with SHA-256. Nothing else is part of the release (no waveforms, processed arrays, logs or audit files).

| File | Bytes | SHA-256 | Role |
|---|---|---|---|
| CITATION.cff | 600 | `0245b661309a4556a52490c20ebaa0050626b741bb20c6ee380d6c1702199e65` | citation metadata |
| FREEZE.md | 7676 | `018fb376f68b10a1f7244fc15d8d7c730f4318d3cb29f186f80020a285a19e1c` | design as frozen (historical, unchanged) |
| FREEZE_AMENDMENTS.md | 10649 | `21463009be8e3be371eb2a9daccaa18bb4bc01b6a1867eb249e4d3cec17059e0` | frozen vs as-run vs post-hoc; source map |
| LICENSE | 2099 | `76c9c13ef0cf811fed0e6509b7cdcaf750762fc26a9cce046bc0526337238ac8` | licence and data credits |
| PRIOR_ART.md | 9291 | `d036281c2677ba179ec11a9010ae9f71e8594c6063aa4a3bec99b39a0a42fa1f` | prior work |
| README.md | 11059 | `c40351eeebfcccab8be63576e1619c86f00d7432af8d7e5a8ba839a6153df7c9` | overview and status |
| RESULT.md | 13899 | `a38c5dde48265384072d5428b428d519e924e17920fd32a46aba191a40bd3bd8` | full result, caveats, rerun |
| STATIONS.md | 1795 | `ae13555b31508191c00fbb4303947f79499e0b0466dfda12323863b2dde89fef` | station/channel manifest and exclusions |
| TIMELINE.md | 1884 | `dcad9d050165ab61ead9feab38b472eaf65bfadd643d310e4e2f824e499d4d52` | file-system times |
| code/calib.py | 3665 | `afdf019a2a72f02f575e19914bc5a3501810904b36e003a22d65819ca535838a` | amplitude-magnitude calibration |
| code/common.py | 5384 | `c953b6f3e18c96c90eda0086e3992991a03464e27a0743b9fa9081e70e46436f` | shared definitions |
| code/download.sh | 1381 | `10aa1b170094e9502e5bf116a3693c67b53532b18cb0a6b7131bd1d9a58cf679` | fetch waveforms and StationXML |
| code/expected_missing_days.txt | 38 | `2555a157842ad7e1579742183c37d0eb7149621e3672ff9e4b9b68aa1bca9206` | day files empty upstream |
| code/features.py | 1385 | `af6ba3415761758305aa29f9c399a70477cb5941f31852ca06e6105805073cfe` | 1 s energy ratios and z scores |
| code/gate.py | 560 | `ccd4b9f3882f8c0b4ef3cef53146dc4b70b72ced00cf70161676e8c11286ad04` | control gate |
| code/grid.py | 1808 | `f52ceda72a926687c0a3156fc8ee0445e4ec9239a5cf2cfdb142104b2e61c634` | travel times |
| code/physics.py | 2705 | `8307107e9b033a12f34a5bedcd945c38230b2debbb326911dd421be733819fd2` | energy scenario (labelled) |
| code/ponly.py | 671 | `cbb64e5ef9e6806b8beca68ecb524a316e61b5eb24ae5a268825ec9ee308ab0a` | single-band fits (exploratory) |
| code/posthoc_casy2019.py | 2940 | `643548d498922503528fbf3d8eee0ebae9068f1e88df65eb8ed7845ba95bd58b` | post-hoc diagnostic of the 2019 IU.CASY pick (v1.1.0) |
| code/posthoc_export.py | 1239 | `63ba4818e6b6e309da5c7fd835bf292e21a2d064b7073325a009adeab2bb4496` | post-hoc land-leg table |
| code/posthoc_java.py | 7487 | `498cf96281e7466e32c3f94b685e46e24e11ea762e76329c0648c656c8ad2a67` | post-hoc single-location check, 2026 Java candidate (v1.1.0) |
| code/posthoc_tail.py | 2522 | `f2078fd22d2d462b315905d10ae9aad0c0aa8cc40f147166f274e12d5e31fef4` | post-hoc cutoff diagnostic |
| code/posthoc_tmask.py | 8972 | `702f4909bd60bd893e17d7e3925aad87253efdb83d928a33b71328a9cf416bca` | post-hoc T-path restriction |
| code/preprocess.py | 2700 | `0d90643861d12d0463a0b2fcecf2cda6eb6909b8e0f0f1d4aa751aaf406495a4` | response removal, 20 sps velocity |
| code/run_all.sh | 4449 | `10e2542f9c2468c65f7f1b5d02498f7c499290181320398a85c74069bdb94831` | staged rebuild with input, cache and control checks |
| code/search.py | 10713 | `60c0c7c519fb99aa30db795e1064e1f5416f650d1744f2aa5be30f0a5851fc28` | frozen search, null, injections, controls, target |
| code/stations.txt | 428 | `de7597ac2c196e6a592d08d6885a0c06307d1f1608ba2651107d365cf2302e27` | final 17-station manifest (NET STA LOC CHA SERVICE) |
| code/taper_check.py | 3695 | `8d78e57872b09b0909af6d461bad227585b0c72439c96a7e53e284d9cbf27a11` | post-hoc taper check |
| data/isc_event_604091439_2026-12-13.txt | 960 | `d85cac681b663fe3bf8111bc18b8664abfd09c11a1151af5c7fdc2878b96ad47` | ISC record for the control event |
| data/ne_10m_coastline.geojson | 10110735 | `6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6` | Natural Earth 1:10m coastline, commit a726d637 (public domain) |
| data/usgs_comcat_snapshot_2026-12-13.csv | 29352 | `2cdf356e4f75b71267414fcc5c0692d617ee943f08946c7ae3faf47d131113ac` | USGS ComCat query used (public domain); free-text `place` column blanked for release (not used by the code; each event keeps its USGS id) |
| referee/R1_REFEREE_REPORT.md | 23528 | `215641e1820e331b04e82c471f3de2efbfaac0ccb8167fb82ad4395955f99784` | referee round 1 |
| referee/R2_REFEREE_REPORT.md | 21890 | `d85b39d40792e17c874de6645dd162a8860ec7015d71e107033c599b8facac20` | referee round 2 |
| referee/RESPONSE.md | 3212 | `4393b695fea11ec6d868c094a0d50d1adf447b7fd56af45979502e30be07bd31` | responses, one line per item |
| requirements.txt | 40 | `4a3b16371bd3ef5e1191e7d336120b95971016b666e2fbc84bff57ff7b0ba438` | Python packages |
| results/calib.json | 1088 | `fb11e68005a352dfbd45fc6432ac23317fd69191620ab3eba57e9f56c114808e` | frozen result |
| results/inject_result.json | 442 | `2670c6bf4614a9a5b04051186fecff7efd5a14c9aa19f429b75dab84cb1d807d` | frozen result |
| results/null_result.json | 322 | `ff9621dcd15f79df49dc067e8142161aa4662d20620b2c8c0a837dde7c7cf0e2` | frozen result |
| results/physics.json | 2810 | `fa688d2b91a333005ba5e5b62845d431e8836a451ad3a704bb6e00ca8d10c1c1` | frozen result |
| results/ponly.json | 146 | `b9196033f3a9393af36e6af527ecbca8b506dfd6a3ef229ff538fbce6b5631d1` | frozen result |
| results/posctrl_java_result.json | 234 | `f5cedba470841dbdca553d8deedea730a99b28fdb289b6dfd2289576f426d2b5` | frozen result |
| results/posctrl_main_result.json | 259 | `13eb659e68ff556d231f788a4e0e629a4d7a023b6d62befbeb9221f9f5a9de84` | frozen result |
| results/posthoc_casy2019.json | 5767 | `461e1e26eb08ff311cdc15e6f0c4baba52d3a686184a454d063f7c7eba7c0638` | post-hoc result (v1.1.0) |
| results/posthoc_island.json | 1027 | `08e0ef60a9cf23fdb52636631c1babe48f6c2a25c43b69a50414ee89206795ea` | post-hoc result |
| results/posthoc_island_injections.csv | 11404 | `132287f5678e61018ececf94543c9fccefae24054ba7426e04337f59234d1151` | post-hoc result |
| results/posthoc_island_null.csv | 27867 | `e777595c9f8d93bc4d7cbd2b51b9d374ca04aef69ba74e303b6e3d15af597015` | post-hoc result |
| results/posthoc_java.json | 4425 | `2790887e71dd7012b40b33156347d1b0838c85d19dcba83fb04df94bbcce019b` | post-hoc result (v1.1.0) |
| results/posthoc_landlegs.json | 10697 | `f34da33ff2f8ff92c0656692f06d9a78a80e6c2d54b4f5374dbc2b7721c60b4c` | post-hoc result |
| results/posthoc_leg50.json | 1032 | `5bb6dc1f6ce46c4a4b069afb703deddd5b0859d850b327b956c6a3983d804097` | post-hoc result |
| results/posthoc_leg50_injections.csv | 11467 | `cc03adb0f87d9d8de07e5b79c16e21fa8499d684ed7fae2ba5edc49a136155f8` | post-hoc result |
| results/posthoc_leg50_null.csv | 27847 | `be923b036fa614e614d18bf4ab3edd4b2e6549a2ca21b8c8d8baa56ca46c0eb6` | post-hoc result |
| results/posthoc_none.json | 1036 | `c73d1cb23d2ebfe02980f7e628baadd7f53a627ce60a0f5e7d6bb3c80cf2ac91` | post-hoc result |
| results/posthoc_none_injections.csv | 11548 | `1a59120ee2ff9c6368887d2bbbbabf01136e144d322c6f42d37ed5c163cfff14` | post-hoc result |
| results/posthoc_none_null.csv | 27868 | `15018cb414b7db7b98c509cbf95ad199e06125ffe64138ccea6a8c82fb82aee9` | post-hoc result |
| results/posthoc_tail.json | 6662 | `4a88a4aa6fecd25d0e8a19be4ea25e505f32318091bbc91db19231b6180baacb` | post-hoc result |
| results/posthoc_taper_check.json | 1448 | `afcf4a67c28fa3005a5f6c6e78104e6c782df18f407989cbdf88554e6e24a89f` | post-hoc result |
| results/stations_used.json | 181 | `603512e63821a2216c98e21c9668e4551d1669435c51a39fbd8ddf17d4d9eb4c` | frozen result |
| results/target_result.json | 615 | `057887f0491e8192bdb5f03febd7529dbe219753aae693401786a47dc129041b` | frozen result |
| results/validate_result.json | 115 | `c7b8dd6fbfabd9ce9b5c0a42b2396edb3995c249bb3d1002101e0e84cae1f70a` | frozen result |

## Clean rebuild check (2026-12-13)
The `post` stage of code/run_all.sh (control gate, target, physics, land legs, the three post-hoc T sets with injections, cutoff diagnostic, taper check) was rerun in a fresh directory. That directory held a copy of this release's code/ and data/, plus raw/ and proc/ and only the frozen-stage inputs in out/ (feature files, stations_used.json, null_arc.npy, calib.json and the control results). These results came out byte-identical to the files above: target_result.json, physics.json, posthoc_landlegs.json, posthoc_none.json, posthoc_leg50.json, posthoc_island.json, posthoc_tail.json, posthoc_taper_check.json. So did the regenerated travel-time cache and the three post-hoc null arrays. The CSV tables in results/ were written by that rebuild.
The download, process and frozen stages were not rerun from scratch for this check.

## v1.1.0 rebuild check (2026-12-14)
code/posthoc_casy2019.py and code/posthoc_java.py were rerun in a fresh directory holding a copy of this release's code/, data/ and results/, plus raw/, proc/ and only the frozen-stage inputs in out/ (feature files, stations_used.json, calib.json, target_result.json). Both JSON files came out byte-identical to the ones in results/ (rerun after the final code edit). The same directory first reproduced results/posctrl_java_result.json byte for byte with `search.py posctrl_java`.
