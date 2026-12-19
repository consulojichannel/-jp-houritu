# Round 279 formal integration

[前次の未確定スナップショット](../../data/open278.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/3e6e8c4e8649ee17c10705a5d275a6a0045dd8c0/data/round279.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/3e6e8c4e8649ee17c10705a5d275a6a0045dd8c0/data/open279.bin)

Formal Lean 4.12.0 proof verified (`Round279.lean` SHA-256 `d34b83db18d176efc1d312615390c48a5887ee402e880dccff8c6e71ccc208be`, `round279.bin` SHA-256 `ec8f22987ab0ab5220f1f73c9e6f20eecdaf05c7a27629aeacbaa1b74de2db5d`, `open279.bin` SHA-256 `e36964e192ea21806e54ffb0f5183a82dca07c8afa8ea04a247202cb449a5bbd`, `round279heads.bin` SHA-256 `9466c78b03a1b3b1b73d2d369c5faf6ffe1c0bc8ed83299756c163cb0cd90046`, independent 2-run exit code 0). Parent inputs match R278 published state (`pending278.tsv` `d5c323b6fc35a2391defba7bcebd503964ba5951ba2a61807c54fb3acb11bef9`, `open278.bin` `4d2bbe19ec3bf548e6237a6272fd2e7b2e33e515fc375137cf14da632115ea03`, `round278.bin` `ae1393806afca487f0f044345b7a57b608cdeec7e325b5fe5ac9e5de1d68317e`). Formal promotion of `design480.md`, `design484.md`, `design487`–`490.md` plus `future_wave_preflight.py` fixes (all 11 Wave 279 revision probes registered + full-coverage guard `set(rows) - set(result)` eliminating partial-coverage silent pass) were applied (38/38 sealed originals and 468/468 SHA256SUMS untouched). Wave 279 preflight (11 edition pins, `fixture-wave279`, 11/11 `common_body_projections`) passed, and Primary/Independent 4-output bundles matched 24/24 files under one-shot `compare_runs.py`.

## Decisions

- **480 (`322AC0000000054` Art. 8_3)**: accept **16** (self-refs `322AC0000000054` `2_2(4,13)`, `7_2(本体/1)`, `7_3`, `7_4(4各号列記以外)`, `7_5(3)`, `7_8(2)`, `7_9(1,2)`, `8_3`, middle column verbatim-matched); strictly hold **1** (`12802` — Art. 8(1)(2) substantive conditional restriction `…場合に限る。`).
- **484 (`332AC0000000177` Art. 34_4)**: accept **17** (17/17 self-refs `332AC0000000177` with 6-row `rowspan="2"` column-shift correction and middle column verbatim-matched); hold **0**.
- **487 (`337AC0000000152` Art. 142)**: accept **16** (self-refs `337AC0000000152` 12 + `322AC0000000120` Art. 82 + `403AC0000000109` Art. `27(1)` via `同法` + `323AC0000000135` Art. 2 x2); strictly hold **1** (`282803` — `113(2)` blanket `各号` with branch item `2_2` + range `113(3)-(5)`).
- **488 (`342AC0000000104` Art. 10_6)**: accept **3** (3 same-1985-edition self-refs `342AC0000000104` Art. `15_6(1)` matching all 3 defined terms); strictly hold **14** (`332437, 332452` term changed `俸給`->`報酬` in current `333AC0000000128` Art. `2(1)(5)`; `332441, 332444, 332446, 332448, 332450, 332453, 332456, 332458` Art. 42 drifted to survivor order; `332460–332463` original suppl `13_2` drifted + `13_4, 13_6, 13_7` absent + range).
- **489 (`403AC0000000109` Art. 16)**: accept **17** (17/17: `325AC1000000095` 16 via Art. 8 `給与法` definition including Art. 19 separated from self Art. 19 + self-ref `403AC0000000109` Art. 16 via R00 `育児休業法`); hold **0**.
- **490 (`409CO0000000020` Art. 17)**: accept **16** (`326AC0000000204` 16 via Art. 1 `法` definition); strictly hold **1** (`530972` — self-order Art. `7(1)` blanket `各号`, ruling out wrong-law `326AC0000000204` Art. 7).

## Counts and ledger integrity

- Accepted difference: **85** unique IDs (`W279-01`: 81, `W279-04`: 1, `W279-05`: 3).
- Strictly held in this wave: **17** unique IDs, still `未確定` in `open279.bin` and `pending279.tsv`. No guesses, exclusions, or reclassifications.
- `pending279.tsv` / `open279.bin`: **134,624** (`pending278` 134,709 minus 85).
- `round279.bin`: **153,545** rows (`存在` 144,128 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 11 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round279.lean` (`16,024,912` B) twice, independently, with exit code 0 (`Run 1: 3.4617s`, `Run 2: 3.2600s`).
