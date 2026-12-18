# Round 305 formal integration

[前次の未確定スナップショット](../../data/open304.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/round305.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/open305.bin)

Formal Lean 4.12.0 proof verified (`Round305.lean` SHA-256 `fbaa6ed29299e16ab55adf98930b43b673c63c4dae0e8fd32e5f9f9269e1b208`, `round305.bin` SHA-256 `1f3bc24eed7112a984b690e222944f16a4df5f32d5e36f32050cd264ca4b332a`, `open305.bin` SHA-256 `2f0bb19fd7cd990306ecccded610f24f96f65f5ee774322a81d0c598fc80567f`, `round305heads.bin` SHA-256 `92481113174492a0de077a3a84e4f2dd01301177326258ebed57bfe01f895935`, independent 2-run exit code 0). Parent inputs match R304 published state (`pending304.tsv` `b601c5327660c048fbc691f0fbd4ad54864cdc30328c85269924d88b1c7bee35`, `open304.bin` `fb8554cf8ea7096379536b4b62549986fa345edfd7acfdcd153e9439c18d7a15`, `round304.bin` `72e40c85a262a5d0269a4a0465ed71b6b1e53cdc9b725940a700a4b8a4e274c7`). Wave 305 (`w292_batch_plan.json` W305; Tier 3B 76-law small-law-tail batch, 76 source laws -> 100 destination laws, 146 union pinned current revisions with 30 intersecting; 8 self-law yomikae table col0 citations all strictly held because the table lead-in names the parent law / EC#23 exclusion paren) integrates **246** unconditional primary-source confirmed citations (all 246 MainProvision prose; 82 same-law + 164 cross-law; reducing remaining unconfirmed to **129,106**) across 76 formal designs (`design1528.md`–`design1603.md`, 3 audit-only designs `design1559`/`design1562`/`design1579` with 0 confirmed and all 12 citations strictly held; 73 adopting source laws -> 90 adopted destination laws): 82 `self_prose`, 72 `ch6_pinned_official_title_conj`, 68 `ch5_ctx_def_abbrev`, 13 `ch3b_same_sent_pinned_title_douhou`, 8 `ch3b_same_sent_pinned_title_douhou_conj`, 3 `ch3_same_sent_douhou_conj`. Strictly held 52 citations (9 `trailing_paren_restriction`, 8 `ec76_conj_chain_upper_narabini_switch`, 6 `clause_tail_limiting_paren`, 6 `ec79c_range_chain_final_modifier_paren`, 4 `ec23_table_lead_in_paren_excl`, 4 `ec64_junyo_prefixed_compound_abbrev`, 4 `enclosing_conditional_paren`, 4 `self_table_lead_in_ext_law`, 2 `chain_final_korera_junyo_paren`, 2 `ec26_sibling_or_script_hazard`, 1 `clause_tail_exclusion_paren`, 1 `ec30_kagiri_renyokei`, 1 `ec79_chain_final_junyo_or_cond_paren`) remain `未確定` in `pending305.tsv` and `open305.bin` without guessing or exclusion (Japanese reasons from the 82-code `hold_reason_jp_map_w305.json`). `egov_v2/future_wave_preflight.py` registered 44 new revisions (+138 article probes, +0 new `S:` probes) and extended 82 existing revisions (+220 article probes), bringing total registered revisions from 1,184 to **1,228** while preserving all 35 prior `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 305 preflight (`preflight_ready`, 146 edition pins, 146/146 `common_body_projections` covering all 431 W305 articles, `fixture-wave305` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 304/304 files under one-shot `compare_runs.py` with full symmetric EC#1..EC#80 guards plus the new **EC#79(c)** range-chain final modifier parenthesis guard (`ec79c_range_chain_final_modifier_paren`: a junyo-inclusion / conditional / exclusion / limitation parenthesis reached through a same-law `から…まで` continuation; 6 holds, independently implemented in each track; 15 Phase-3 first-reason holds: 8 `ec76_conj_chain_upper_narabini_switch`, 1 `ec79_chain_final_junyo_or_cond_paren`, 6 `ec79c_range_chain_final_modifier_paren`). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1528 (`141AC0000000050` 水害予防組合法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1529 (`211AC0000000070` 健康保険法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1530 (`308AC0000000057` 小切手法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1531 (`322AC0000000026` 学校教育法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1532 (`322M40000040093` 日本銀行国庫金取扱規程 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1533 (`322M40000080011` 学校教育法施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1534 (`323AC0000000124` 大麻草の栽培の規制に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1535 (`323AC0000000125` 温泉法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1536 (`323AC0000000168` 少年法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1537 (`323AC0000000193` 損害保険料率算出団体に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1538 (`323M40000100002` 栄養士法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1539 (`325AC0000000144` 生活保護法 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1540 (`325AC1000000137` 漁港及び漁場の整備等に関する法律 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1541 (`326AC0000000180` 国土調査法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1542 (`326AC1000000249` 森林法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1543 (`327AC0100000239` 旅行業法 → 1 dst laws)**: accept **3**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1544 (`328M50000080028` 私立学校教職員共済法施行規則 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1545 (`329AC0000000061` 関税法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1546 (`331AC0000000162` 地方教育行政の組織及び運営に関する法律 → 3 dst laws)**: accept **3**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1547 (`333AC0000000006` 銃砲刀剣類所持等取締法 → 2 dst laws)**: accept **2**; strictly hold **2** (`clause_tail_limiting_paren` 2).
- **1548 (`333AC0000000192` 国民健康保険法 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1549 (`333M50000100053` 国民健康保険法施行規則 → 3 dst laws)**: accept **3**; strictly hold **1** (`ec64_junyo_prefixed_compound_abbrev` 1).
- **1550 (`334AC0000000137` 最低賃金法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1551 (`335M50000400033` 特許登録令施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1552 (`336AC0000000081` 技術研究組合法 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1553 (`337AC0000000134` 不当景品類及び不当表示防止法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1554 (`338AC0000000133` 老人福祉法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1555 (`338M50010000005` 漁業の許可及び取締り等に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1556 (`339AC0000000129` 母子及び父子並びに寡婦福祉法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1557 (`340CO0000000282` 砂糖及びでん粉の価格調整に関する法律施行令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1558 (`340M50000040011` 所得税法施行規則 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1559 (`340M50004000020` 河川附帯工事の費用負担に関する事務取扱規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`self_table_lead_in_ext_law` 4). **[audit-only partition: 0 confirmed / all held]**
- **1560 (`343AC0000000100` 都市計画法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1561 (`344AC0000000064` 職業能力開発促進法 → 2 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1562 (`344M50004000049` 都市計画法施行規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`chain_final_korera_junyo_paren` 2, `clause_tail_limiting_paren` 1, `trailing_paren_restriction` 1). **[audit-only partition: 0 confirmed / all held]**
- **1563 (`346AC0000000111` 積立式宅地建物販売業法 → 1 dst laws)**: accept **1**; strictly hold **3** (`ec79c_range_chain_final_modifier_paren` 3).
- **1564 (`347M50002000032` 労働安全衛生規則 → 2 dst laws)**: accept **3**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1565 (`350AC0000000028` 作業環境測定法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1566 (`351M50000040028` 連結財務諸表の用語、様式及び作成方法に関する規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1567 (`353AC0000000036` 森林組合法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1568 (`354AC0000000004` 民事執行法 → 1 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1569 (`358AC1000000032` 貸金業法 → 2 dst laws)**: accept **2**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 1, `trailing_paren_restriction` 1).
- **1570 (`358M50000800041` 海洋汚染防止設備及び大気汚染防止検査対象設備型式承認規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1571 (`362AC0000000029` 外国医師等が行う臨床修練等に係る医師法第十七条等の特例等に関する法律 → 3 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1572 (`403M50400000005` 暴力団員による不当な行為の防止等に関する法律の規定に基づく意見聴取の実施に関する規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1573 (`407AC0000000112` 容器包装に係る分別収集及び再商品化の促進等に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1574 (`407AC1000000102` 沖縄県における駐留軍用地跡地の有効かつ適切な利用の推進に関する特別措置法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1575 (`409AC0000000048` 日本私立学校振興・共済事業団法 → 2 dst laws)**: accept **3**; strictly hold **1** (`ec30_kagiri_renyokei` 1).
- **1576 (`410AC0000000137` 一般会計における債務の承継等に伴い必要な財源の確保に係る特別措置に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1577 (`410M50000040124` 保険契約者等の保護のための特別の措置等に関する命令 → 1 dst laws)**: accept **3**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1578 (`412M50000002128` 資産の流動化に関する法律施行規則 → 2 dst laws)**: accept **3**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1579 (`414CO0000000362` 社債、株式等の振替に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **4** (`ec23_table_lead_in_paren_excl` 4). **[audit-only partition: 0 confirmed / all held]**
- **1580 (`414M60000100022` 確定給付企業年金法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1581 (`414M60001400007` 使用済自動車の再資源化等に関する法律施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1582 (`415AC0000000110` 心神喪失等の状態で重大な他害行為を行った者の医療及び観察等に関する法律 → 3 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1583 (`415M60000200095` 独立行政法人農業者年金基金法施行規則 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1584 (`416AC0000000063` 裁判員の参加する刑事裁判に関する法律 → 3 dst laws)**: accept **1**; strictly hold **3** (`clause_tail_limiting_paren` 1, `ec76_conj_chain_upper_narabini_switch` 2).
- **1585 (`416AC0000000078` 特定外来生物による生態系等に係る被害の防止に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1586 (`417M60000F00006` 鉱工業品及びその加工技術に係る日本産業規格への適合性の認証に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1587 (`418M60000002044` 特定目的会社の計算に関する規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1588 (`419M60000800080` 地域公共交通の活性化及び再生に関する法律施行規則 → 2 dst laws)**: accept **1**; strictly hold **3** (`enclosing_conditional_paren` 2, `trailing_paren_restriction` 1).
- **1589 (`419M60000F40001` 中小企業団体の組織に関する法律施行規則 → 2 dst laws)**: accept **1**; strictly hold **3** (`ec79_chain_final_junyo_or_cond_paren` 1, `trailing_paren_restriction` 2).
- **1590 (`420M60000442001` 経済産業省・財務省・内閣府関係株式会社商工組合中央金庫法施行規則 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **1591 (`421RJNJ08012007` 人事院規則八―一二（職員の任免） → 2 dst laws)**: accept **1**; strictly hold **3** (`ec79c_range_chain_final_modifier_paren` 3).
- **1592 (`423AC0000000029` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律 → 1 dst laws)**: accept **2**; strictly hold **2** (`ec26_sibling_or_script_hazard` 2).
- **1593 (`423AC0000000117` 東日本大震災からの復興のための施策を実施するために必要な財源の確保に関する特別措置法 → 2 dst laws)**: accept **3**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1594 (`426AC0000000124` 国際連合安全保障理事会決議第千二百六十七号等を踏まえ我が国が実施する財産の凍結等に関する特別措置法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1595 (`426CO0000000155` 行政手続における特定の個人を識別するための番号の利用等に関する法律施行令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1596 (`426M60000002044` 子ども・子育て支援法施行規則 → 1 dst laws)**: accept **2**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 1, `trailing_paren_restriction` 1).
- **1597 (`430AC0000000068` 都市農地の貸借の円滑化に関する法律 → 2 dst laws)**: accept **1**; strictly hold **3** (`ec64_junyo_prefixed_compound_abbrev` 3).
- **1598 (`501M60000F00006` 電磁的記録に係る日本産業規格への適合性の認証に関する省令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1599 (`501M60001F8A002` 役務に係る日本産業規格への適合性の認証に関する命令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1600 (`502M60000200047` 漁業法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **1601 (`503AC0000000060` プラスチックに係る資源循環の促進等に関する法律 → 1 dst laws)**: accept **2**; strictly hold **2** (`clause_tail_limiting_paren` 2).
- **1602 (`505AC0000000067` 性的な姿態を撮影する行為等の処罰及び押収物に記録された性的な姿態の影像に係る電磁的記録の消去等に関する法律 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1603 (`506AC0000000058` スマートフォンにおいて利用される特定ソフトウェアに係る競争の促進に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **246** unique IDs (`W305-03`: 25, `W305-04`: 146, `W305-05`: 3, `W305-06`: 72; roles: `ch3_same_sent_douhou_conj`: 3, `ch3b_same_sent_pinned_title_douhou`: 13, `ch3b_same_sent_pinned_title_douhou_conj`: 8, `ch5_ctx_def_abbrev`: 68, `ch6_pinned_official_title_conj`: 72, `self_prose`: 82; layers: `MainProvision`: 246).
- Audit-only partitions (0 confirmed / all held): **3** (`1559` 河川附帯工事の費用負担に関する事務取扱規則 0/4, `1562` 都市計画法施行規則 0/4, `1579` 社債、株式等の振替に関する法律施行令 0/4); 73 adopting partitions.
- Strictly held in this wave: **52** unique IDs (`chain_final_korera_junyo_paren` 2, `clause_tail_exclusion_paren` 1, `clause_tail_limiting_paren` 6, `ec23_table_lead_in_paren_excl` 4, `ec26_sibling_or_script_hazard` 2, `ec30_kagiri_renyokei` 1, `ec64_junyo_prefixed_compound_abbrev` 4, `ec76_conj_chain_upper_narabini_switch` 8, `ec79_chain_final_junyo_or_cond_paren` 1, `ec79c_range_chain_final_modifier_paren` 6, `enclosing_conditional_paren` 4, `self_table_lead_in_ext_law` 4, `trailing_paren_restriction` 9), still `未確定` in `open305.bin` and `pending305.tsv`. No guesses, exclusions, or reclassifications.
- `pending305.tsv` / `open305.bin`: **129,106** (`pending304` 129,352 minus 246).
- `round305.bin`: **159,063** rows (`存在` 149,646 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 146 union pinned current editions (76 source + 100 destination laws, 30 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 3. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round305.lean` (`16,455,055` B) twice, independently, with exit code 0 (`Run 1: 3.0064s`, `Run 2: 2.9305s`).
