# Round 294 formal integration

[前次の未確定スナップショット](../../data/open293.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/9104f1e52a9f58e6049e02cd79a69461ce17151c/data/round294.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/9104f1e52a9f58e6049e02cd79a69461ce17151c/data/open294.bin)

Formal Lean 4.12.0 proof verified (`Round294.lean` SHA-256 `26ff4d7d54553dc8a4ef2abb62a025bcd8e27e87f028369e4fc524ac46df32e6`, `round294.bin` SHA-256 `4eef6de9f9b38aa2307b456330889ad0d85d21fad6604cd56f3cd482eaf757af`, `open294.bin` SHA-256 `d07a64aa4d2fccd8ab4f4dbd32bb11a2ed3445c610e51541ac4d86882285214c`, `round294heads.bin` SHA-256 `2433d9de3b7da713b29f11ea3ff4dd5b85c208fd436728aa8ed18e9b9d7c409f`, independent 2-run exit code 0). Parent inputs match R293 published state (`pending293.tsv` `651314e1a3e4723c0fe5c5c6d9dae69a4686f1b576446e31c2ab994e1bf29bd7`, `open293.bin` `cacbd341c5bfb258706f4595236cdeb089a1fdb9017cd9f03926e34b7b0af822`, `round293.bin` `2c38ae60f0c502a044217fd08993d7a8e56ffe1e8f98e63984fbededd500ad21`). Wave 294 integrates **274** unconditional primary-source confirmed citations (all 274 MainProvision: 273 prose [105 same-law + 168 cross-law] + 1 self-law yomikae table col0 [`JP261214-304050` col1 verbatim verified]; Tier 1 high-density `w292_batch_plan.json` W294 reducing remaining unconfirmed to **131,686**) across 14 formal designs (`design1287.md`–`design1300.md`, 0 audit-only designs; 14 adopting source laws -> 27 adopted destination laws within 38 union pinned current revisions): 105 `self_prose`, 81 `ch6_pinned_official_title_conj`, 56 `ch5_ctx_def_abbrev`, 25 `ch3b_same_sent_pinned_title_douhou_conj`, 6 `ch3b_same_sent_pinned_title_douhou`, 1 `table_self_col0`. Strictly held 21 citations (12 `enclosing_conditional_paren`, 4 `trailing_paren_restriction`, 3 `clause_tail_exclusion_paren`, 2 `clause_tail_limiting_paren`) remain `未確定` in `pending294.tsv` and `open294.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 9 new revisions (+112 article probes, +0 new `S:` probes) and extended 24 existing revisions (+179 article probes), bringing total registered revisions from 1,047 to **1,056** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 294 preflight (`preflight_ready`, 38 edition pins, 38/38 `common_body_projections` covering all 313 W294 articles, `fixture-wave294` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 56/56 files under one-shot `compare_runs.py` with full EC#1..EC#53 guards. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1287 (`138AC0000000053` 鉄道抵当法 → 1 dst laws)**: accept **19**; strictly hold **0** (none).
- **1288 (`322AC0000000067` 地方自治法 → 5 dst laws)**: accept **19**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1289 (`322CO0000000016` 地方自治法施行令 → 5 dst laws)**: accept **18**; strictly hold **2** (`clause_tail_exclusion_paren` 1, `enclosing_conditional_paren` 1).
- **1290 (`325AC0000000131` 電波法 → 1 dst laws)**: accept **22**; strictly hold **0** (none).
- **1291 (`325AC1000000100` 公職選挙法 → 2 dst laws)**: accept **23**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1292 (`326AC0100000198` 投資信託及び投資法人に関する法律 → 4 dst laws)**: accept **21**; strictly hold **0** (none).
- **1293 (`326M50000800074` 道路運送車両法施行規則 → 1 dst laws)**: accept **18**; strictly hold **4** (`enclosing_conditional_paren` 3, `trailing_paren_restriction` 1).
- **1294 (`335AC0000000105` 道路交通法 → 1 dst laws)**: accept **18**; strictly hold **2** (`clause_tail_limiting_paren` 1, `trailing_paren_restriction` 1).
- **1295 (`340AC0000000034` 法人税法 → 2 dst laws)**: accept **17**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1296 (`411M50000100036` 介護保険法施行規則 → 5 dst laws)**: accept **21**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **1297 (`417AC0000000085` 物資の流通の効率化に関する法律 → 6 dst laws)**: accept **20**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1298 (`418M60000010012` 会社法施行規則 → 1 dst laws)**: accept **16**; strictly hold **4** (`clause_tail_exclusion_paren` 2, `enclosing_conditional_paren` 2).
- **1299 (`419AC0000000059` 地域公共交通の活性化及び再生に関する法律 → 3 dst laws)**: accept **22**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1300 (`426CO0000000336` 特定秘密の保護に関する法律施行令 → 1 dst laws)**: accept **20**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **274** unique IDs (`W294-01`: 1, `W294-03`: 51, `W294-04`: 149, `W294-06`: 73; roles: `ch3b_same_sent_pinned_title_douhou`: 6, `ch3b_same_sent_pinned_title_douhou_conj`: 25, `ch5_ctx_def_abbrev`: 56, `ch6_pinned_official_title_conj`: 81, `self_prose`: 105, `table_self_col0`: 1; layers: `MainProvision`: 274).
- Strictly held in this wave: **21** unique IDs (`clause_tail_exclusion_paren` 3, `clause_tail_limiting_paren` 2, `enclosing_conditional_paren` 12, `trailing_paren_restriction` 4), still `未確定` in `open294.bin` and `pending294.tsv`. No guesses, exclusions, or reclassifications.
- `pending294.tsv` / `open294.bin`: **131,686** (`pending293` 131,960 minus 274).
- `round294.bin`: **156,483** rows (`存在` 147,066 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 38 union pinned current editions (14 source + 31 destination, 7 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Zero audit-only partitions. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round294.lean` (`16,275,745` B) twice, independently, with exit code 0 (`Run 1: 4.1177s`, `Run 2: 4.0687s`).
