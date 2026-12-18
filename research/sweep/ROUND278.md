# Round 278 formal integration

[前次の未確定スナップショット](../../data/open277.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/24588d0dfdf8ce1e03f8af100266e768763b8a7d/data/round278.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/24588d0dfdf8ce1e03f8af100266e768763b8a7d/data/open278.bin)

Formal Lean 4.12.0 proof verified (`Round278.lean` SHA-256 `50d19a149121c7c896c71ad7b58c1180cb15d5b587a4397ac0eeacc892827033`, `round278.bin` SHA-256 `ae1393806afca487f0f044345b7a57b608cdeec7e325b5fe5ac9e5de1d68317e`, `open278.bin` SHA-256 `4d2bbe19ec3bf548e6237a6272fd2e7b2e33e515fc375137cf14da632115ea03`, `round278heads.bin` SHA-256 `7861dc33dca7a6957c99554f4308843fe54e5d538d2a6ff5bc1414c5f6e2fc18`, independent 2-run exit code 0). Parent inputs match R277 published state (`pending277.tsv` `8bdf64ea3d99e9233565c44cb1d7ae6a9b3549fc1f94246984e879ce4117242e`, `open277.bin` `1ea1f66f3b8d390543d47abb34f546fd1345c06b40fca53162826044ae2603ca`, `round277.bin` `55719b422c8107b053bfe4885e2c2d6ad0c4d3e09a3d312150bbdb4c9ba62db7`). Formal promotion of `design476.md`, `design481`–`483.md`, `design485`–`486.md` plus the 2 targeted fixes (`future_wave_preflight.py` 14-revision projection probes + zero-probe guard, `prepare_future_wave.py` line 25 lexical `os.path.abspath`) were applied (38/38 sealed originals and 468/468 SHA256SUMS untouched). Wave 278 preflight (14 edition pins, `fixture-wave278`, 14/14 `common_body_projections`) passed, and Primary/Independent 4-output bundles matched 24/24 files under one-shot `compare_runs.py`.

## Decisions

- **476 (`426CO0000000074` Art. 74)**: accept **14** (`413AC0000000050` 7 + `413CO0000000424` 7 via Art. 2 definitions, 2 reading-replacement tables verbatim-matched); strictly hold **4** (`795170`, `795172`, `795180`, `795183` — Act No. 63 of 2013 absent from fixed catalog).
- **481 (`323CO0000000326` Art. 4_5)**: accept **15** (`323AC0000000205` 12 via Art. 1 `法` definition + `323CO0000000326` Art. `1_5` 3 self-refs); strictly hold **2** (`49382` paragraph range `29(1)-(3)`, `49388` exclusion clause `29(3)`).
- **482 (`323CO0000000326` Art. 5_5_12)**: accept **17** (17/17: `418AC0000000048` 14 + `323AC0000000205` 3 via `同法`, 5 rows verbatim-matched); hold **0**.
- **483 (`326M50000800091` Art. 65_8)**: accept **17** (17/17: self-refs `326M50000800091` 15 with captions/body verified + `326AC0000000149` 2 via Art. 1 `法` definition and mutatis chain `22_3(2)->22_2(7)->10`); hold **0**.
- **485 (`332M50000040015` Art. 3_19)**: accept **17** (17/17: `332AC0000000026` 15 with `rowspan` column-shift correction + self-refs `332M50000040015` Art. `3_18(5)(3)` 2, ruling out `332CO0000000043`); hold **0**.
- **486 (`333M50000010038` Art. 12)**: accept **13** (`417M60000010018` 11 + `416CO0000000379` Art. `7(1)(1,2)` 2 via `令` definition); strictly hold **4** (`239364` range `24-26`, `239380` range `57-63`, `239396` range+exclusion `181-182_2`, `239418` `44(1)` kakugo+exclusion).

## Counts and ledger integrity

- Accepted difference: **93** unique IDs (`W278-01`: 65, `W278-02`: 15, `W278-03`: 7, `W278-05`: 6).
- Strictly held in this wave: **10** unique IDs, still `未確定` in `open278.bin` and `pending278.tsv`. No guesses, exclusions, or reclassifications.
- `pending278.tsv` / `open278.bin`: **134,709** (`pending277` 134,802 minus 93).
- `round278.bin`: **153,460** rows (`存在` 144,043 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 14 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round278.lean` (`16,022,959` B) twice, independently, with exit code 0 (`Run 1: 2.9930s`, `Run 2: 2.9306s`).
