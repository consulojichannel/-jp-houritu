# Round 275 formal integration

[前次の未確定スナップショット](../../data/open274.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/0057a84f1096443f6955c9174186420802ce025c/data/round275.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/0057a84f1096443f6955c9174186420802ce025c/data/open275.bin)

Formal Lean 4.12.0 proof verified (`Round275.lean` SHA-256 `03416089356be87be5c15090be0002717e0c6d909679eb4bde7fb497ad2b487f`, `round275.bin` SHA-256 `4f1f157ba3a56b36ed62a855a0e10a9ffad2ca50d8b7c5146eb8b5da384ea26f`, `open275.bin` SHA-256 `3e9b2c474ea60dbe65524ed136fb13de5b5bd9c49f8de4de9efaa727407845e7`, `round275heads.bin` SHA-256 `b7082622b900308c6411d964f53856d076958d11644ce5019a1c4533e19b5d7a`, independent 2-run exit code 0). Parent inputs match R274 published state (`pending274.tsv` `d0654fabc7143e596e3f84d4b21f3a78681efe04ef680bde53b626cc312eee88`, `open274.bin` `d78c9968df42f165afb40421c485495b5d3784e6520e3dee1484a57a1e00ecb4`, `round274.bin` `81e9f32409bec695d3dc7159fa0c8892021b007352983685938be9ac6b25846e`). Wave 275 preflight (`design461`–`464`, corrected `design466`; 11 edition pins) passed, and the formal 4-output bundles of the Primary and Independent tracks were equivalent under one-shot `compare_runs.py` (20/20 files identical).

## Decisions

- **461 (`329CO0000000179` Art. 140)**: accept **17** reading-table upper-column citations of 災害救助法施行令 (`322CO0000000225`); hold `168137` (exclusion clause inside a range citation).
- **462 (`337AC0000000152` Art. 144-3)**: accept **18** (17 own-law + `282859` 市町村立学校職員給与負担法 Art. 2); hold 0.
- **463 (`342AC0000000081` Art. 20)**: accept **15**; hold `331241`, `331249`, `331259` (range citations).
- **464 (`342AC0000000081` Art. 30-51)**: accept **16** (including the parenthetical Art. 15-4(5) citations); hold `331572`, `331573` (range citations).
- **466 (`342M50004000002` Art. 15)**: accept **15** (8 都市緑地法施行規則 Art. 35(1) items + 7 古都保存法 Art. 13/14 citations). The working note `design466.md` previously named 古都保存法 as `341AC0000000001`; that ID exists in no local source. The source rule defines 古都保存法 as 昭和四十一年法律第一号, which is `341AC1000000001` (current edition `341AC1000000001_20250601_504AC0000000068`). Hold `337327`, `337333`, `337334` (range / 各号 citations).
- Partition 465 (18) and all other held cohorts are unchanged and remain `未確定`.

## Counts and ledger integrity

- Accepted difference: **81** unique IDs (`W275-01`: 74, `W275-06`: 7).
- Strictly held in this wave: **9** unique IDs, still `未確定` in `open275.bin` and `pending275.tsv`. No guesses, exclusions or reclassifications.
- `pending275.tsv` / `open275.bin`: **134,964** (`pending274` 135,045 minus 81).
- `round275.bin`: **153,205** rows (`存在` 143,788 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 11 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round275.lean` (`16,010,062` B) twice, independently, with exit code 0 (`Run 1: 2.9020s`, `Run 2: 2.9121s`).
