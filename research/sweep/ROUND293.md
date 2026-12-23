# Round 293 formal integration

[前次の未確定スナップショット](../../data/open292.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/104e7a41b4333f00825ec930a4384585bab3f497/data/round293.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/104e7a41b4333f00825ec930a4384585bab3f497/data/open293.bin)

Formal Lean 4.12.0 proof verified (`Round293.lean` SHA-256 `447abe04954beb85b01a87b6e22ece245113377a7b783c5f9e04239a8dadb65a`, `round293.bin` SHA-256 `2c38ae60f0c502a044217fd08993d7a8e56ffe1e8f98e63984fbededd500ad21`, `open293.bin` SHA-256 `cacbd341c5bfb258706f4595236cdeb089a1fdb9017cd9f03926e34b7b0af822`, `round293heads.bin` SHA-256 `b011e8f3668f2b7c269f5a8b0f8b8bdc80235aba7e2a236d93c346c6cd997aea`, independent 2-run exit code 0). Parent inputs match R292 published state (`pending292.tsv` `2733a77de9cfadd053604e01272aa8b36518f5aeec634679337b401d9414d9a7`, `open292.bin` `fbd3c1d6da2c65bd4637171dd929051c0844bf178504a0a9e9b16a01ba2a02b2`, `round292.bin` `622ff09753ed55582a86ab627598a4bba94be9d29bbeafaee7b6212b953f0b11`). Wave 293 integrates **249** unconditional primary-source confirmed citations (all 249 MainProvision prose: 141 same-law + 108 cross-law; Tier 1 high-density `w292_batch_plan.json` W293 breaking below 132,000 remaining unconfirmed to **131,960**) across 8 formal designs (`design1279.md`–`design1286.md`, 0 audit-only designs; 8 adopting source laws -> 40 adopted destination laws within 44 union pinned current revisions): 141 `self_prose`, 74 `ch6_pinned_official_title_conj`, 17 `ch3b_same_sent_pinned_title_douhou`, 13 `ch5_ctx_def_abbrev`, 3 `ch3b_same_sent_pinned_title_douhou_conj`, 1 `ch3_same_sent_douhou`. Strictly held 31 citations (18 `enclosing_conditional_paren`, 6 `clause_tail_exclusion_paren`, 3 `ec30_kagiri_renyokei`, 2 `clause_tail_limiting_paren`, 2 `trailing_paren_restriction`) remain `未確定` in `pending293.tsv` and `open293.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 9 new revisions (+51 article probes, +0 new `S:` probes) and extended 30 existing revisions (+199 article probes), bringing total registered revisions from 1,038 to **1,047** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 293 preflight (`preflight_ready`, 44 edition pins, 44/44 `common_body_projections` covering all 272 W293 articles, `fixture-wave293` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 32/32 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1279 (`321AC0000000039` 金融機関再建整備法 → 1 dst laws)**: accept **31**; strictly hold **2** (`clause_tail_exclusion_paren` 1, `enclosing_conditional_paren` 1).
- **1280 (`324AC0000000195` 土地改良法 → 2 dst laws)**: accept **27**; strictly hold **7** (`clause_tail_limiting_paren` 1, `ec30_kagiri_renyokei` 2, `enclosing_conditional_paren` 3, `trailing_paren_restriction` 1).
- **1281 (`332M50000040015` 租税特別措置法施行規則 → 14 dst laws)**: accept **34**; strictly hold **4** (`clause_tail_limiting_paren` 1, `ec30_kagiri_renyokei` 1, `enclosing_conditional_paren` 2).
- **1282 (`345AC0000000137` 廃棄物の処理及び清掃に関する法律 → 2 dst laws)**: accept **41**; strictly hold **3** (`clause_tail_exclusion_paren` 3).
- **1283 (`407CO0000000425` 保険業法施行令 → 8 dst laws)**: accept **26**; strictly hold **0** (none).
- **1284 (`408M50000040005` 保険業法施行規則 → 5 dst laws)**: accept **15**; strictly hold **13** (`clause_tail_exclusion_paren` 1, `enclosing_conditional_paren` 12).
- **1285 (`409AC0000000049` 密集市街地における防災街区の整備の促進に関する法律 → 10 dst laws)**: accept **32**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1286 (`419AC0000000088` 更生保護法 → 3 dst laws)**: accept **43**; strictly hold **1** (`trailing_paren_restriction` 1).

## Counts and ledger integrity

- Accepted difference: **249** unique IDs (`W293-03`: 40, `W293-04`: 123, `W293-05`: 11, `W293-06`: 75; roles: `ch3_same_sent_douhou`: 1, `ch3b_same_sent_pinned_title_douhou`: 17, `ch3b_same_sent_pinned_title_douhou_conj`: 3, `ch5_ctx_def_abbrev`: 13, `ch6_pinned_official_title_conj`: 74, `self_prose`: 141; layers: `MainProvision`: 249).
- Strictly held in this wave: **31** unique IDs (`clause_tail_exclusion_paren` 6, `clause_tail_limiting_paren` 2, `ec30_kagiri_renyokei` 3, `enclosing_conditional_paren` 18, `trailing_paren_restriction` 2), still `未確定` in `open293.bin` and `pending293.tsv`. No guesses, exclusions, or reclassifications.
- `pending293.tsv` / `open293.bin`: **131,960** (`pending292` 132,209 minus 249; below 132,000 milestone achieved).
- `round293.bin`: **156,209** rows (`存在` 146,792 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 44 union pinned current editions (8 source + 41 destination, 5 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Zero audit-only partitions. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round293.lean` (`16,250,354` B) twice, independently, with exit code 0 (`Run 1: 4.3228s`, `Run 2: 4.3372s`).
