# Round 280 formal integration

[前次の未確定スナップショット](../../data/open279.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/359d57096f1cfc56054f23f890c1cb63c5062d56/data/round280.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/359d57096f1cfc56054f23f890c1cb63c5062d56/data/open280.bin)

Formal Lean 4.12.0 proof verified (`Round280.lean` SHA-256 `a667136e34fd59c3c78567e928d34c646514e33af3bc22b5498a038748c35d39`, `round280.bin` SHA-256 `ed57a6e2077b65c49f854733d9c527c4543472d511b44698dac3fcafc9bc5ed6`, `open280.bin` SHA-256 `a8bbfc9b1afb709161912ef27a93756fd1c870f7217a8e596093177d13a38377`, `round280heads.bin` SHA-256 `0824e4f1f98ce0646d9ab4b11efd858470de58f6f34ea115add946f509cc7fa1`, independent 2-run exit code 0). Parent inputs match R279 published state (`pending279.tsv` `ec9eb7d816013303e1c307b83e1033b5ff68543d0b35446eff569864ad95807c`, `open279.bin` `e36964e192ea21806e54ffb0f5183a82dca07c8afa8ea04a247202cb449a5bbd`, `round279.bin` `ec8f22987ab0ab5220f1f73c9e6f20eecdaf05c7a27629aeacbaa1b74de2db5d`). Wave 280 covers the 15 batch400 partitions P491–P542 that contain upper-column (col0) syntax candidates. A citation is confirmed only when the whole upper cell of a 3-column reading-replacement table is one self-law structural unit, the governing lead-in (and any paragraph it refers back to) carries no foreign/parent/old-law marker, and every middle-column phrase of the covered rows occurs verbatim in that unit of the same current edition. Formal design notes `design491.md`–`design542.md` (15) were added and all 12 Wave 280 revisions were registered in the `future_wave_preflight.py` probes (full-coverage guard kept; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Wave 280 preflight (12 edition pins, `fixture-wave280`, 12/12 `common_body_projections`) passed, and Primary/Independent bundles matched 60/60 files under one-shot `compare_runs.py`.

## Decisions

- **491 (`411AC0000000081` Art. 25)**: accept **3** col0 self-unit citations; strictly hold **14** (`outside_w280_col0_scope` 14).
- **496 (`325AC1000000100` Art. 41_2)**: accept **5** col0 self-unit citations; strictly hold **11** (`outside_w280_col0_scope` 11).
- **503 (`407M50000200040` Art. 31)**: accept **6** col0 self-unit citations; strictly hold **10** (`outside_w280_col0_scope` 10).
- **505 (`409AC0000000123` Art. 115_12_2)**: accept **0** col0 self-unit citations; strictly hold **16** (`leadin_marker` 5, `outside_w280_col0_scope` 11).
- **506 (`409AC0000000123` Art. 72_2)**: accept **0** col0 self-unit citations; strictly hold **16** (`leadin_marker` 5, `outside_w280_col0_scope` 11).
- **507 (`409AC0000000123` Art. 78_2_2)**: accept **0** col0 self-unit citations; strictly hold **16** (`leadin_marker` 5, `outside_w280_col0_scope` 11).
- **509 (`502AC1000000078` Art. 57)**: accept **1** col0 self-unit citations; strictly hold **15** (`outside_w280_col0_scope` 15).
- **512 (`332AC0000000026` Art. 67_18)**: accept **2** col0 self-unit citations; strictly hold **13** (`outside_w280_col0_scope` 13).
- **515 (`342AC0000000081` Art. 15_4)**: accept **2** col0 self-unit citations; strictly hold **13** (`complex_col0_cell` 1, `outside_w280_col0_scope` 12).
- **518 (`409AC0000000123` Art. 115_2_2)**: accept **0** col0 self-unit citations; strictly hold **15** (`leadin_marker` 5, `outside_w280_col0_scope` 10).
- **526 (`417M60000200019` Art. 20)**: accept **3** col0 self-unit citations; strictly hold **12** (`outside_w280_col0_scope` 12).
- **527 (`419AC1000000051` Art. 52_2)**: accept **4** col0 self-unit citations; strictly hold **11** (`outside_w280_col0_scope` 11).
- **538 (`337CO0000000352` Art. 20)**: accept **9** col0 self-unit citations; strictly hold **5** (`outside_w280_col0_scope` 5).
- **541 (`359AC0000000086` Art. 12_2)**: accept **1** col0 self-unit citations; strictly hold **13** (`outside_w280_col0_scope` 13).
- **542 (`401AC0000000083` Art. 37)**: accept **4** col0 self-unit citations; strictly hold **10** (`outside_w280_col0_scope` 10).

## Counts and ledger integrity

- Accepted difference: **40** unique IDs (`W280-01`: 40).
- Strictly held in this wave: **190** unique IDs (`complex_col0_cell` 1, `leadin_marker` 20, `outside_w280_col0_scope` 169), still `未確定` in `open280.bin` and `pending280.tsv`. No guesses, exclusions, or reclassifications.
- `pending280.tsv` / `open280.bin`: **134,584** (`pending279` 134,624 minus 40).
- `round280.bin`: **153,585** rows (`存在` 144,168 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 12 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round280.lean` (`16,031,024` B) twice, independently, with exit code 0 (`Run 1: 3.0481s`, `Run 2: 3.2330s`).
