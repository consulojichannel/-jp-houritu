# Round 297 formal integration

[前次の未確定スナップショット](../../data/open296.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/round297.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/open297.bin)

Formal Lean 4.12.0 proof verified (`Round297.lean` SHA-256 `2f8234f9010a6eafb8152af6eccbfea9c651176cb67006ba26e79ea333ab98f7`, `round297.bin` SHA-256 `a3cc17b76f3f6757b1a0e22bf2aeb7b16062641457c4d26282b47b1cd1c4bac6`, `open297.bin` SHA-256 `57923d867330e3fb83edeef572c0ce0ce4b6e8eb82af0627bc3b8a0beb74e361`, `round297heads.bin` SHA-256 `2e32a06271284f037deab13194b759132c1abccd9ed7de0ad96be1572afaa2ce`, independent 2-run exit code 0). Parent inputs match R296 published state (`pending296.tsv` `c803f105b19c56e35516a5c2d0e92a40e34f4a05acae3924371145cc2ec6d1b9`, `open296.bin` `1422d74ab0fc4edea7268a5a1a1ce62829505f5746656263191b41cd8b1a0b15`, `round296.bin` `4317ff65281937c29d3ebc92644288a6c274cd783c872594e5cd230596a10288`). Wave 297 advances Tier 2 (`w292_batch_plan.json` W297) by integrating **263** unconditional primary-source confirmed citations (all 263 MainProvision: 253 prose [70 same-law + 183 cross-law] + 10 self-law yomikae table col0, reducing remaining unconfirmed to **130,977** [breaking below 131,000]) across 36 formal designs (`design1337.md`–`design1372.md`, including 1 zero-confirmed audit-only design `design1357.md` [`401AC0000000083`, 0/7]; 35 adopting source laws -> 66 adopted destination laws within 89 union pinned current revisions): 82 `ch6_pinned_official_title_conj`, 79 `ch5_ctx_def_abbrev`, 70 `self_prose`, 18 `ch3b_same_sent_pinned_title_douhou`, 10 `table_self_col0`, 2 `ch3_same_sent_douhou_conj`, 2 `ch3b_same_sent_pinned_title_douhou_conj`. Strictly held 32 citations (12 `enclosing_conditional_paren`, 7 `ec23_table_lead_in_paren_excl`, 4 `ec26_sibling_or_script_hazard`, 4 `trailing_paren_restriction`, 2 `clause_tail_exclusion_paren`, 2 `ec24_junyo_chain_hazard`, 1 `ec57_omitted_para_on_multi_para_article`) remain `未確定` in `pending297.tsv` and `open297.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 32 new revisions (+140 article probes, +0 new `S:` probes) and extended 45 existing revisions (+176 article probes), bringing total registered revisions from 1,071 to **1,103** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 297 preflight (`preflight_ready`, 89 edition pins, 89/89 `common_body_projections` covering all 369 W297 articles, `fixture-wave297` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 144/144 files under one-shot `compare_runs.py` with full EC#1..EC#59 guards (including symmetric EC#57 application to self-law prose and per-item Subitem1 association). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1337 (`306AC0000000042` 無尽業法 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **1338 (`309M10011000001` 漁船特殊規程 → 2 dst laws)**: accept **6**; strictly hold **3** (`clause_tail_exclusion_paren` 1, `ec24_junyo_chain_hazard` 2).
- **1339 (`323AC0000000122` 風俗営業等の規制及び業務の適正化等に関する法律 → 2 dst laws)**: accept **9**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1340 (`323M40000100011` 児童福祉法施行規則 → 3 dst laws)**: accept **7**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1341 (`324AC0000000100` 建設業法 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **1342 (`324CO0000000310` 連合国財産である株式の回復に関する政令 → 2 dst laws)**: accept **7**; strictly hold **1** (`ec57_omitted_para_on_multi_para_article` 1).
- **1343 (`326AC0000000045` 社会福祉法 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **1344 (`327AC1000000176` 宅地建物取引業法 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1345 (`329CO0000000179` 自衛隊法施行令 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1346 (`329M50000002040` 自衛隊法施行規則 → 1 dst laws)**: accept **6**; strictly hold **1** (`ec26_sibling_or_script_hazard` 1).
- **1347 (`329M50000080026` 教育職員免許法施行規則 → 2 dst laws)**: accept **6**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1348 (`332M50000100041` 自然公園法施行規則 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **1349 (`332M50000800030` 危険物船舶運送及び貯蔵規則 → 4 dst laws)**: accept **8**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1350 (`336AC0000000159` 割賦販売法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **1351 (`337AC0000000069` 建物の区分所有等に関する法律 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **1352 (`337AC0000000152` 地方公務員等共済組合法 → 8 dst laws)**: accept **7**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **1353 (`340AC0000000033` 所得税法 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **1354 (`341AC0000000126` 入会林野等に係る権利関係の近代化の助長に関する法律 → 3 dst laws)**: accept **6**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1355 (`349AC1000000092` 国土利用計画法 → 1 dst laws)**: accept **8**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **1356 (`350M50004000020` 大都市地域における住宅及び住宅地の供給の促進に関する特別措置法施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **1357 (`401AC0000000083` 貨物自動車運送事業法 → 1 dst laws)**: accept **0**; strictly hold **7** (`ec23_table_lead_in_paren_excl` 7). **[audit-only partition: 0 confirmed / all held]**
- **1358 (`403AC0000000076` 育児休業、介護休業等育児又は家族介護を行う労働者の福祉に関する法律 → 1 dst laws)**: accept **6**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1359 (`403M50400000004` 暴力団員による不当な行為の防止等に関する法律施行規則 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **1360 (`405M50000400070` 特定計量器検定検査規則 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1361 (`407AC0000000011` 阪神・淡路大震災の被災者等に係る国税関係法律の臨時特例に関する法律 → 3 dst laws)**: accept **7**; strictly hold **0** (none).
- **1362 (`411AC0000000136` 組織的な犯罪の処罰及び犯罪収益の規制等に関する法律 → 4 dst laws)**: accept **7**; strictly hold **0** (none).
- **1363 (`412M50000002129` 投資信託及び投資法人に関する法律施行規則 → 2 dst laws)**: accept **5**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **1364 (`412M50400000013` 通信傍受規則 → 1 dst laws)**: accept **7**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1365 (`416M60000200107` 動物用医薬品等取締規則 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **1366 (`418M60000010013` 会社計算規則 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **1367 (`419AC0000000037` 国際刑事裁判所に対する協力等に関する法律 → 3 dst laws)**: accept **9**; strictly hold **0** (none).
- **1368 (`423AC0000000051` 非訟事件手続法 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **1369 (`423M60000008095` 有線一般放送の品質に関する技術基準を定める省令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **1370 (`424AC0000000025` 福島復興再生特別措置法 → 4 dst laws)**: accept **9**; strictly hold **0** (none).
- **1371 (`430M60001FCA001` 産業競争力強化法施行規則 → 3 dst laws)**: accept **6**; strictly hold **3** (`ec26_sibling_or_script_hazard` 3).
- **1372 (`503M60000002035` 金融サービス仲介業者等に関する内閣府令 → 3 dst laws)**: accept **6**; strictly hold **1** (`enclosing_conditional_paren` 1).

## Counts and ledger integrity

- Accepted difference: **263** unique IDs (`W297-01`: 10, `W297-03`: 26, `W297-04`: 147, `W297-05`: 12, `W297-06`: 68; roles: `ch3_same_sent_douhou_conj`: 2, `ch3b_same_sent_pinned_title_douhou`: 18, `ch3b_same_sent_pinned_title_douhou_conj`: 2, `ch5_ctx_def_abbrev`: 79, `ch6_pinned_official_title_conj`: 82, `self_prose`: 70, `table_self_col0`: 10; layers: `MainProvision`: 263).
- Audit-only partition (0 confirmed / all held): `1357` (`design1357.md`, `401AC0000000083` 貨物自動車運送事業法: 7 strictly held; `map1357.json={}`, `skip1357.json={7:'held'}`, `para1357.json=[{},{}]`, `headers1357.json={}`).
- Strictly held in this wave: **32** unique IDs (`clause_tail_exclusion_paren` 2, `ec23_table_lead_in_paren_excl` 7, `ec24_junyo_chain_hazard` 2, `ec26_sibling_or_script_hazard` 4, `ec57_omitted_para_on_multi_para_article` 1, `enclosing_conditional_paren` 12, `trailing_paren_restriction` 4), still `未確定` in `open297.bin` and `pending297.tsv`. No guesses, exclusions, or reclassifications.
- `pending297.tsv` / `open297.bin`: **130,977** (`pending296` 131,240 minus 263; below 131,000 milestone).
- `round297.bin`: **157,192** rows (`存在` 147,775 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 89 union pinned current editions (36 source + 70 destination, 17 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). One audit-only partition (`1357`, `401AC0000000083`, 0/7 confirmed). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round297.lean` (`16,326,603` B) twice, independently, with exit code 0 (`Run 1: 2.9957s`, `Run 2: 2.8954s`).
