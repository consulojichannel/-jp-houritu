# Round 298 formal integration

[前次の未確定スナップショット](../../data/open297.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/39b8cc0ff5248c1ad37796f8a4b5e1accb0afeeb/data/round298.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/39b8cc0ff5248c1ad37796f8a4b5e1accb0afeeb/data/open298.bin)

Formal Lean 4.12.0 proof verified (`Round298.lean` SHA-256 `d6df3615214d5b85df295a3c4552c6cd546679b74b494c35b32ada5bbe6762cb`, `round298.bin` SHA-256 `709ffeaa749aba3d7dd386ef532b27dc275db6194c3abdaa44268ae0a7b3801f`, `open298.bin` SHA-256 `fea3c626797c9e572942151c86cb4cf6dde1bfe409054db2f14b6b651f04d5c1`, `round298heads.bin` SHA-256 `7baa38d70fb642c768d8ca6f8e418af9622827a117bd7fef972fa9447261a031`, independent 2-run exit code 0). Parent inputs match R297 published state (`pending297.tsv` `3cbce655f315a5776a5e87e00d957beb6966eb6508d0d9368d97a5954ebb1e21`, `open297.bin` `57923d867330e3fb83edeef572c0ce0ce4b6e8eb82af0627bc3b8a0beb74e361`, `round297.bin` `a3cc17b76f3f6757b1a0e22bf2aeb7b16062641457c4d26282b47b1cd1c4bac6`). Wave 298 completes Tier 2 (`w292_batch_plan.json` W298) with the first single-round >300 acceptance by integrating **308** unconditional primary-source confirmed citations (all 308 MainProvision: 296 prose [74 same-law + 222 cross-law] + 12 self-law yomikae table col0, reducing remaining unconfirmed to **130,669**) across 63 formal designs (`design1373.md`–`design1435.md`, including 3 zero-confirmed audit-only designs `design1391.md` [`333M50000100046`, 0/5], `design1397.md` [`336M50000100001`, 0/5], and `design1425.md` [`418M60001C00001`, 0/5]; 60 adopting source laws -> 104 adopted destination laws within 147 union pinned current revisions): 96 `ch6_pinned_official_title_conj`, 78 `ch5_ctx_def_abbrev`, 74 `self_prose`, 41 `ch3b_same_sent_pinned_title_douhou`, 12 `table_self_col0`, 7 `ch3b_same_sent_pinned_title_douhou_conj`. Strictly held 37 citations (10 `enclosing_conditional_paren`, 7 `trailing_paren_restriction`, 5 `ec23_table_lead_in_paren_excl`, 5 `self_table_lead_in_ext_law`, 4 `ec26_sibling_or_script_hazard`, 2 `clause_tail_limiting_paren`, 2 `self_table_lead_in_not_yomikae`, 1 `chain_final_korera_junyo_paren`, 1 `clause_tail_exclusion_paren`) remain `未確定` in `pending298.tsv` and `open298.bin` without guessing or exclusion. `egov_v2/future_wave_preflight.py` registered 34 new revisions (+116 article probes, +0 new `S:` probes) and extended 92 existing revisions (+292 article probes), bringing total registered revisions from 1,103 to **1,137** while preserving all 35 prior `S:` probes and full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 298 preflight (`preflight_ready`, 147 edition pins, 147/147 `common_body_projections` covering all 482 W298 articles, `fixture-wave298` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 252/252 files under one-shot `compare_runs.py` with full EC#1..EC#60 guards (including symmetric EC#57 self/cross prose application, EC#60 self-table col2 relative-article drift check, EC#20 exact `この号及び次号` sibling-order scoping, and per-item Subitem1 association). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1373 (`130AC0000000029` 砂防法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1374 (`212AC0000000048` 恩給法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1375 (`212AC0000000050` 陪審法 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1376 (`322AC1000000136` 最高裁判所裁判官国民審査法 → 1 dst laws)**: accept **3**; strictly hold **2** (`self_table_lead_in_not_yomikae` 2).
- **1377 (`323M40000100063` 児童福祉施設の設備及び運営に関する基準 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1378 (`325AC0000000289` 鉱業法 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **1379 (`325AC0000000292` 鉱業等に係る土地利用の調整手続等に関する法律 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1380 (`325AC0100000123` 精神保健及び精神障害者福祉に関する法律 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **1381 (`325CO0000000089` 公職選挙法施行令 → 1 dst laws)**: accept **4**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1382 (`325M50000400088` 火薬類取締法施行規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1383 (`325M50080000010` 放送法施行規則 → 3 dst laws)**: accept **5**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1384 (`326AC0000000149` 船舶職員及び小型船舶操縦者法 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1385 (`327AC0000000229` 農地法 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1386 (`327AC1000000180` 道路法 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **1387 (`331M50000040086` 債権管理事務取扱規則 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **1388 (`332AC0000000094` 滞納処分と強制執行等との手続の調整に関する法律 → 2 dst laws)**: accept **5**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1389 (`333AC0000000128` 国家公務員共済組合法 → 5 dst laws)**: accept **4**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1390 (`333M50000040054` 国家公務員共済組合法施行規則 → 4 dst laws)**: accept **7**; strictly hold **0** (none).
- **1391 (`333M50000100046` 調理師法施行規則 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec23_table_lead_in_paren_excl` 5). **[audit-only partition: 0 confirmed / all held]**
- **1392 (`334AC0000000127` 商標法 → 2 dst laws)**: accept **1**; strictly hold **4** (`ec26_sibling_or_script_hazard` 4).
- **1393 (`334AC0000000141` 国民年金法 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1394 (`334M50002000023` 中小企業退職金共済法施行規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1395 (`335AC0000000037` 知的障害者福祉法 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **1396 (`335M50000002060` 道路交通法施行規則 → 2 dst laws)**: accept **3**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1397 (`336M50000100001` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行規則 → 2 dst laws)**: accept **0**; strictly hold **5** (`enclosing_conditional_paren` 5). **[audit-only partition: 0 confirmed / all held]**
- **1398 (`337AC0000000066` 国税通則法 → 5 dst laws)**: accept **6**; strictly hold **0** (none).
- **1399 (`337CO0000000352` 地方公務員等共済組合法施行令 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1400 (`337M5000008A001` 地方公務員等共済組合法施行規程 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **1401 (`340CO0000000096` 所得税法施行令 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1402 (`341M50000400053` 一般高圧ガス保安規則 → 2 dst laws)**: accept **3**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **1403 (`343AC0000000074` 砂利採取法 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1404 (`345AC0000000136` 海洋汚染等及び海上災害の防止に関する法律 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **1405 (`347CO0000000186` 沖縄振興開発金融公庫法施行令 → 2 dst laws)**: accept **4**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1406 (`347M50002000034` クレーン等安全規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1407 (`347M50002000041` 電離放射線障害防止規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1408 (`348AC0000000053` 農水産業協同組合貯金保険法 → 5 dst laws)**: accept **6**; strictly hold **0** (none).
- **1409 (`348M50000002062` 自然環境保全法施行規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1410 (`350AC0000000067` 大都市地域における住宅及び住宅地の供給の促進に関する特別措置法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1411 (`357M50000040010` 銀行法施行規則 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **1412 (`358M50000800040` 海洋汚染等及び海上災害の防止に関する法律の規定に基づく事業場の認定に関する規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1413 (`360M50400000001` 風俗営業等の規制及び業務の適正化等に関する法律施行規則 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **1414 (`361M50000400088` コンビナート等保安規則 → 4 dst laws)**: accept **6**; strictly hold **0** (none).
- **1415 (`405M50000800003` 国際観光ホテル整備法施行規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1416 (`406AC0000000005` 政党助成法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1417 (`410AC0000000114` 感染症の予防及び感染症の患者に対する医療に関する法律 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **1418 (`412AC0000000075` 犯罪被害者等の権利利益の保護を図るための刑事手続に付随する措置に関する法律 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1419 (`412AC0000000101` 金融サービスの提供及び利用環境の整備等に関する法律 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **1420 (`413M60000100175` 確定拠出年金法施行規則 → 3 dst laws)**: accept **4**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1421 (`414AC0000000190` 金融機関等の組織再編成の促進に関する特別措置法 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1422 (`415CO0000000329` 独立行政法人水資源機構法施行令 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **1423 (`416AC0000000112` 武力攻撃事態等における国民の保護のための措置に関する法律 → 5 dst laws)**: accept **6**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1424 (`416AC0000000128` 金融機能の強化のための特別措置に関する法律 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **1425 (`418M60001C00001` 特定特殊自動車排出ガスの規制等に関する法律施行規則 → 1 dst laws)**: accept **0**; strictly hold **5** (`self_table_lead_in_ext_law` 5). **[audit-only partition: 0 confirmed / all held]**
- **1426 (`419AC1000000051` 日本国憲法の改正手続に関する法律 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1427 (`419M60000010028` 一般社団法人及び一般財団法人に関する法律施行規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1428 (`424AC0000000031` 新型インフルエンザ等対策特別措置法 → 2 dst laws)**: accept **3**; strictly hold **2** (`clause_tail_limiting_paren` 1, `trailing_paren_restriction` 1).
- **1429 (`425AC0000000048` 国際的な子の奪取の民事上の側面に関する条約の実施に関する法律 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1430 (`425AC0000000055` 大規模災害からの復興に関する法律 → 5 dst laws)**: accept **5**; strictly hold **1** (`chain_final_korera_junyo_paren` 1).
- **1431 (`425AC0000000098` 産業競争力強化法 → 5 dst laws)**: accept **5**; strictly hold **0** (none).
- **1432 (`426AC0000000058` 少年院法 → 2 dst laws)**: accept **4**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1433 (`426AC0000000059` 少年鑑別所法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1434 (`504AC0000000043` 経済施策を一体的に講ずることによる安全保障の確保の推進に関する法律 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **1435 (`505M60000100072` 中小事業主が行う事業に従事する者等の労働災害等に係る共済事業に関する法律施行規則 → 3 dst laws)**: accept **5**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **308** unique IDs (`W298-01`: 12, `W298-02`: 1, `W298-03`: 26, `W298-04`: 168, `W298-05`: 4, `W298-06`: 97; roles: `ch3b_same_sent_pinned_title_douhou`: 41, `ch3b_same_sent_pinned_title_douhou_conj`: 7, `ch5_ctx_def_abbrev`: 78, `ch6_pinned_official_title_conj`: 96, `self_prose`: 74, `table_self_col0`: 12; layers: `MainProvision`: 308).
- Audit-only partitions (0 confirmed / all held): `1391` (`design1391.md`, `333M50000100046` 調理師法施行規則: 5 strictly held), `1397` (`design1397.md`, `336M50000100001` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行規則: 5 strictly held), `1425` (`design1425.md`, `418M60001C00001` 特定特殊自動車排出ガスの規制等に関する法律施行規則: 5 strictly held); each emitted `map={}`, `skip={5:'held'}`, `para=[{},{}]`, `headers={}`.
- Strictly held in this wave: **37** unique IDs (`chain_final_korera_junyo_paren` 1, `clause_tail_exclusion_paren` 1, `clause_tail_limiting_paren` 2, `ec23_table_lead_in_paren_excl` 5, `ec26_sibling_or_script_hazard` 4, `enclosing_conditional_paren` 10, `self_table_lead_in_ext_law` 5, `self_table_lead_in_not_yomikae` 2, `trailing_paren_restriction` 7), still `未確定` in `open298.bin` and `pending298.tsv`. No guesses, exclusions, or reclassifications.
- `pending298.tsv` / `open298.bin`: **130,669** (`pending297` 130,977 minus 308; Tier 2 completed).
- `round298.bin`: **157,500** rows (`存在` 148,083 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 147 union pinned current editions (63 source + 111 destination, 27 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Three audit-only partitions (`1391`, `1397`, `1425`, each 0/5 confirmed). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round298.lean` (`16,350,739` B) twice, independently, with exit code 0 (`Run 1: 3.0116s`, `Run 2: 3.4198s`).
