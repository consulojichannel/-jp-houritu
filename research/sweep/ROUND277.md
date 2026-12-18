# Round 277 formal integration

[前次の未確定スナップショット](../../data/open276.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/round277.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/open277.bin)

Formal Lean 4.12.0 proof verified (`Round277.lean` SHA-256 `61ef279b18672a1b099af38c7c67cf0f1ef2d7a7cd537bdf28f237da8704cae6`, `round277.bin` SHA-256 `55719b422c8107b053bfe4885e2c2d6ad0c4d3e09a3d312150bbdb4c9ba62db7`, `open277.bin` SHA-256 `1ea1f66f3b8d390543d47abb34f546fd1345c06b40fca53162826044ae2603ca`, `round277heads.bin` SHA-256 `7d272cc7bcfdb5eb936106ee3ee44bc7c5dd10ceba0c354a5fdf40f80e244f7d`, independent 2-run exit code 0). Parent inputs match R276 published state (`pending276.tsv` `fe5fbcd7215b207e49bbe7618b7d5e74b925af88609e9b923066ac7ffc3c829a`, `open276.bin` `63fe20d66d08acadb4fc3ab056c0db6200fbf875f45f35bae9a80bb2cb7b7bde`, `round276.bin` `aae6cd056595f82b740b0fa92c47da1ff1221424591b78baccbfa4fd6a5466c7`). Formal promotion of `design473`–`475.md` and `design477`–`479.md` plus the 4 fixes to `future_wave_preflight.py` (17-revision projection probes, wave-273 guard condition, dynamic previous-round key/message, lexical `os.path.abspath`) were applied (38/38 sealed originals and 468/468 SHA256SUMS untouched). Wave 277 preflight (17 edition pins, `fixture-wave277`, 17/17 `common_body_projections`) passed, and Primary/Independent 4-output bundles matched 24/24 files under one-shot `compare_runs.py`.

## Decisions

- **473 (`414CO0000000026` Art. 4)**: accept **18** (18/18: `335CO0000000270` Art. `26_6` + `335AC0000000105` via `335CO0000000270` Art. 1 `法` definition); hold **0**.
- **474 (`423CO0000000244` Art. 5)**: accept **11** (`337AC0000000152`, `337CO0000000352`, `327CO0000000368`, self-refs); strictly hold **7** (3 `各号` `766388/766390/766395`, 2 shifted `215IO0000000243` `44(2)` `766411/766416`, 2 mutatis-gateway-shifted `43_3(3)` `766412/766417`).
- **475 (`423CO0000000244` Art. 8)**: accept **11** (`325AC0000000226`, `419CO0000000318` verbatim-matched, `327CO0000000368`, self-refs); strictly hold **7** (1 `各号` `766588`, 2 shifted `419CO0000000318` items `766590/766598`, 2 shifted `215IO0000000243` `44(2)` `766614/766619`, 2 mutatis-gateway-shifted `43_3(3)` `766615/766620`).
- **477 (`426M60000182002` Art. 26)**: accept **18** (18/18: `322M40000080011` P1 mutatis enumeration + reading-replacement table); hold **0**.
- **478 (`428M60000048005` Art. 18)**: accept **18** (18/18: 3 reading-replacement tables via `329M50000002023` Art. 1 `法`=`325AC0000000226` and Art. `1_4_2` `政令`=`325CO0000000245`); hold **0**.
- **479 (`501AC0000000057` Art. 50)**: accept **15** (`403AC0000000059` via Art. 40 definition + 3 self-refs); strictly hold **3** (`845757`, `845767`, `845769` `各号`).

## Counts and ledger integrity

- Accepted difference: **91** unique IDs (`W277-01`: 42, `W277-02`: 29, `W277-04`: 9, `W277-06`: 11).
- Strictly held in this wave: **17** unique IDs, still `未確定` in `open277.bin` and `pending277.tsv`. No guesses, exclusions, or reclassifications.
- `pending277.tsv` / `open277.bin`: **134,802** (`pending276` 134,893 minus 91).
- `round277.bin`: **153,367** rows (`存在` 143,950 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 17 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round277.lean` (`16,021,163` B) twice, independently, with exit code 0 (`Run 1: 3.1030s`, `Run 2: 2.8927s`).
