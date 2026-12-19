# Round 276 formal integration

[前次の未確定スナップショット](../../data/open275.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/round276.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/open276.bin)

Formal Lean 4.12.0 proof verified (`Round276.lean` SHA-256 `7f411945af06a73daa3a44f2c82add1047957ecfb19503ed5036e89d392708db`, `round276.bin` SHA-256 `aae6cd056595f82b740b0fa92c47da1ff1221424591b78baccbfa4fd6a5466c7`, `open276.bin` SHA-256 `63fe20d66d08acadb4fc3ab056c0db6200fbf875f45f35bae9a80bb2cb7b7bde`, `round276heads.bin` SHA-256 `e797ae2c42791b9099b0a8e814a47599189b0934f039496e4be7abddcf5f0c9b`, independent 2-run exit code 0). Parent inputs match R275 published state (`pending275.tsv` `1dec516d2a82e0104311bce753727bece8c50f83656dbcf1e0bfff633d9f2463`, `open275.bin` `3e9b2c474ea60dbe65524ed136fb13de5b5bd9c49f8de4de9efaa727407845e7`, `round275.bin` `4f1f157ba3a56b36ed62a855a0e10a9ffad2ca50d8b7c5146eb8b5da384ea26f`). Pre-integration corrections to `design467`–`472.md`, `design469/471_evidence.jsonl`, and `prepare_future_wave.py` line 100 regex (`_000000000000000`) were applied (38/38 sealed originals and 468/468 SHA256SUMS untouched). Wave 276 preflight (23 edition pins, including `407M50000100007_19950303_000000000000000`) passed, and Primary/Independent 4-output bundles matched 24/24 files under one-shot `compare_runs.py`.

## Decisions

- **467 (`347CO0000000158` Art. 74)**: accept **9** 水産業協同組合法 (`323AC0000000242`) citations; strictly hold **9** (6 Okinawa 1969 Law 95 + 3 abolished `326CO0000000141`).
- **468 (`347M50002000047` Art. 3)**: accept **15** non-range entries in the 1972 effective-date table (6 target current editions, `rowspan="2"`, 2005 rename of `347M50002000039`); strictly hold **3** (`385961`, `385973`, `385974` `から…まで` ranges with branch articles `6_2`/`6_3`).
- **469 (`351M50000008035` Art. 2)**: accept **8** (5 MainProvision + 3 `503AC1000000019` basic `SupplProvision` `S5`/`S6` with `sw_suppl=1`); strictly hold **10** (6 abolished/missing laws, 2 pre-2010 `416AC0000000059`, 2 `sw_suppl=0` layer mismatch `403250`/`403251`).
- **470 (`354AC0000000004` Art. 21-2)**: accept **18** (18/18 Paragraph 1 Civil Procedure Act `408AC0000000109` exclusions; 0 `<Table>` elements); hold **0**.
- **471 (`407M50000100007` Art. 6)**: accept **7** self-reference citations in the unchanged 1995 original ordinance (`407M50000100007_19950303_000000000000000`); strictly hold **11** (2 self-ref `各号` + 9 external 1995 Health Insurance Act/Rules citations affected by 2002 renumbering/absence).
- **472 (`412AC0000000101` Art. 77)**: accept **14** 金融商品取引法 (`323AC0000000025`) reading-replacement table citations; strictly hold **4** (`571316`/`571327`/`571330` sub-item ranges, `571338` `各号`).

## Counts and ledger integrity

- Accepted difference: **71** unique IDs (`W276-01`: 39, `W276-03`: 4, `W276-04`: 19, `W276-05`: 2, `W276-06`: 7).
- Strictly held in this wave: **37** unique IDs, still `未確定` in `open276.bin` and `pending276.tsv`. No guesses, exclusions, or reclassifications.
- `pending276.tsv` / `open276.bin`: **134,893** (`pending275` 134,964 minus 71).
- `round276.bin`: **153,276** rows (`存在` 143,859 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 23 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round276.lean` (`16,019,443` B) twice, independently, with exit code 0 (`Run 1: 3.1497s`, `Run 2: 3.0746s`).
