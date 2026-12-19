# Round 292 formal integration

[前次の未確定スナップショット](../../data/open291.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/round292.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/open292.bin)

Formal Lean 4.12.0 proof verified (`Round292.lean` SHA-256 `01a975441eea1e6b18b9184f226cc0d54d4f27d33c6d89f2920cc124ecaec273`, `round292.bin` SHA-256 `622ff09753ed55582a86ab627598a4bba94be9d29bbeafaee7b6212b953f0b11`, `open292.bin` SHA-256 `fbd3c1d6da2c65bd4637171dd929051c0844bf178504a0a9e9b16a01ba2a02b2`, `round292heads.bin` SHA-256 `c3ec58de0b81282fb8a99c9f2a99700facee78f104b0143a69f0edfebbb975c5`, independent 2-run exit code 0). Parent inputs match R291 published state (`pending291.tsv` `5418f256277eea338bdf79ffc41a18d58126dc2869be8fad59cdf59f46838700`, `open291.bin` `9b2214eb3d113ab54d7cb5116cda7d3cf382d00b4398fb693030b5fe05af79e0`, `round291.bin` `ecad41a024858922cc1a77810536b6ed77eae6bf8285f30ba8c348191bb28623`). Wave 292 integrates **269** unconditional primary-source confirmed citations (all 269 MainProvision prose: 173 same-law + 96 cross-law; Tier 1 high-density `w292_batch_plan.json` W292 reducing remaining unconfirmed to 132,209) across 4 formal designs (`design1275.md`–`design1278.md`, 0 audit-only designs; 4 adopting source laws -> 12 adopted destination laws within 13 union pinned current revisions): 173 `self_prose`, 51 `ch5_ctx_def_abbrev`, 43 `ch6_pinned_official_title_conj`, 2 `ch3b_same_sent_pinned_title_douhou`. Strictly held 24 citations (9 `clause_tail_limiting_paren`, 6 `trailing_paren_restriction`, 4 `clause_tail_exclusion_paren`, 4 `enclosing_conditional_paren`, 1 `chain_final_korera_junyo_paren`) remain `未確定` in `pending292.tsv` and `open292.bin` without guessing or exclusion. Existing 11 revisions in `egov_v2/future_wave_preflight.py` were extended with +208 article probes (0 new revisions, +0 new `S:` probes; total 1,038 revisions and 35 `S:` probes preserved; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 292 preflight (`preflight_ready`, 13 edition pins, 13/13 `common_body_projections` covering all 224 W292 articles, `fixture-wave292` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 16/16 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1275 (`323AC0000000025` 金融商品取引法 → 4 dst laws)**: accept **104**; strictly hold **7** (`chain_final_korera_junyo_paren` 1, `clause_tail_exclusion_paren` 3, `clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **1276 (`335CO0000000270` 道路交通法施行令 → 2 dst laws)**: accept **45**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1277 (`345AC0000000048` 著作権法 → 1 dst laws)**: accept **64**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1278 (`413AC0000000075` 社債、株式等の振替に関する法律 → 6 dst laws)**: accept **56**; strictly hold **15** (`clause_tail_exclusion_paren` 1, `clause_tail_limiting_paren` 8, `enclosing_conditional_paren` 3, `trailing_paren_restriction` 3).

## Counts and ledger integrity

- Accepted difference: **269** unique IDs (`W292-03`: 69, `W292-04`: 131, `W292-06`: 69; roles: `ch3b_same_sent_pinned_title_douhou`: 2, `ch5_ctx_def_abbrev`: 51, `ch6_pinned_official_title_conj`: 43, `self_prose`: 173; layers: `MainProvision`: 269).
- Strictly held in this wave: **24** unique IDs (`chain_final_korera_junyo_paren` 1, `clause_tail_exclusion_paren` 4, `clause_tail_limiting_paren` 9, `enclosing_conditional_paren` 4, `trailing_paren_restriction` 6), still `未確定` in `open292.bin` and `pending292.tsv`. No guesses, exclusions, or reclassifications.
- `pending292.tsv` / `open292.bin`: **132,209** (`pending291` 132,478 minus 269).
- `round292.bin`: **155,960** rows (`存在` 146,543 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 13 union pinned current editions (4 source + 12 destination, 3 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Zero audit-only partitions. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round292.lean` (`16,238,246` B) twice, independently, with exit code 0 (`Run 1: 3.9201s`, `Run 2: 4.1806s`).
