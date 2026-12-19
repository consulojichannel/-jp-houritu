# Round 306 formal integration

[前次の未確定スナップショット](../../data/open305.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/72b068fd0e96930fa232e008bd3f7085511dcc44/data/round306.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/72b068fd0e96930fa232e008bd3f7085511dcc44/data/open306.bin)

Formal Lean 4.12.0 proof verified (`Round306.lean` SHA-256 `0166db6595438ba2bfd28612e3cf4b1c1c05fb00715d8af256d70b7b3170e27e`, `round306.bin` SHA-256 `ac96bf97c52e929ebc1ff775277a3238fe13f393e41c03eb5611c505e44c9056`, `open306.bin` SHA-256 `6b0b37d0f4c61038ee2643c6d1994c03515e47b696875c0277e33cf9ccc032ad`, `round306heads.bin` SHA-256 `171552c6ae2acda01f2ce65c299ce4920812822cc9a43e7c0b738508a2426f2c`, independent 2-run exit code 0). Parent inputs match R305 published state (`pending305.tsv` `41839696fdb76f8b49ef4b6ef935d75ebe5ac786c80dd6d00f082e67afa99ecd`, `open305.bin` `2f0bb19fd7cd990306ecccded610f24f96f65f5ee774322a81d0c598fc80567f`, `round305.bin` `1f3bc24eed7112a984b690e222944f16a4df5f32d5e36f32050cd264ca4b332a`). Wave 306 (`w292_batch_plan.json` W306; Tier 3B 119-law small-law-tail batch, 119 source laws -> 135 destination laws, 213 union pinned current revisions with 41 intersecting; 11 self-law yomikae table col0 citations: 7 confirmed because the table lead-in names only same-law provisions and the middle-column wording matches the destination article verbatim, 4 strictly held by EC#23 table lead-in exclusion paren) integrates **229** unconditional primary-source confirmed citations (all 229 MainProvision: 222 prose + 7 self-law yomikae table col0; 70 same-law + 159 cross-law; reducing remaining unconfirmed to **128,877**) across 119 formal designs (`design1604.md`–`design1722.md`, 11 audit-only designs `design1618`/`design1637`/`design1651`/`design1657`/`design1659`/`design1667`/`design1671`/`design1674`/`design1718`/`design1719`/`design1722` with 0 confirmed and all 29 citations strictly held; 107 adopting source laws -> 108 adopted destination laws): 74 `ch6_pinned_official_title_conj`, 63 `self_prose`, 61 `ch5_ctx_def_abbrev`, 20 `ch3b_same_sent_pinned_title_douhou`, 7 `table_self_col0`, 2 `ch3_same_sent_douhou`, 2 `ch3b_same_sent_pinned_title_douhou_conj`. Strictly held 71 citations (17 `enclosing_conditional_paren`, 17 `trailing_paren_restriction`, 14 `ec76_conj_chain_upper_narabini_switch`, 8 `clause_tail_limiting_paren`, 4 `ec23_table_lead_in_paren_excl`, 2 `clause_tail_exclusion_paren`, 2 `ec20_abbrev_out_of_hierarchical_scope`, 2 `ec79_chain_final_junyo_or_cond_paren`, 1 `chain_final_korera_junyo_paren`, 1 `dirty_old_lawnum_pin_only`, 1 `ec64_junyo_prefixed_compound_abbrev`, 1 `ec77_clause_tail_collective_excl_or_junyo`, 1 `ec79c_range_chain_final_modifier_paren`) remain `未確定` in `pending306.tsv` and `open306.bin` without guessing or exclusion (Japanese reasons from the 82-code `hold_reason_jp_map_w306.json`); this includes 3 IDs that the W306 preparation ledger had confirmed (`598683`/`598704`: `以下この款において「法」` subsection-scoped abbreviation, EC#20; `688059`: `労災保険法` contains the pinned destination title `保険法`, dirty pin) but which both release tracks strictly hold. `egov_v2/future_wave_preflight.py` registered 84 new revisions (+164 article probes, +0 new `S:` probes) and extended 107 existing revisions (+227 article probes), bringing total registered revisions from 1,228 to **1,312** while preserving all 35 prior `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 306 preflight (`preflight_ready`, 213 edition pins, 213/213 `common_body_projections` covering all 473 W306 articles, `fixture-wave306` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 476/476 files under one-shot `compare_runs.py` with full symmetric EC#1..EC#80 + EC#79(c) guards (14 `ec76_conj_chain_upper_narabini_switch`, 1 `ec77_clause_tail_collective_excl_or_junyo`, 2 `ec79_chain_final_junyo_or_cond_paren`, 1 `ec79c_range_chain_final_modifier_paren` Phase-3 first-reason holds). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1604 (`132AC0000000095` 水難救護法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1605 (`138AC0000000052` 担保付社債信託法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1606 (`141AC0000000053` 公証人法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1607 (`322M40000040094` 支出官事務規程 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1608 (`322M40000040095` 出納官吏事務規程 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1609 (`323AC0000000103` 公認会計士法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1610 (`323AC0000000200` 消費生活協同組合法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1611 (`323AC1000000186` 消防法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1612 (`323M40000341001` 消費生活協同組合法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1613 (`324AC0000000187` 海上運送法 → 2 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1614 (`324AC1000000205` 弁護士法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1615 (`324AC1000000283` 身体障害者福祉法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1616 (`325AC0000000132` 放送法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1617 (`325AC0000000239` 商品先物取引法 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1618 (`325M50000002013` 公職選挙法施行規則 → 2 dst laws)**: accept **0**; strictly hold **3** (`trailing_paren_restriction` 3). **[audit-only partition: 0 confirmed / all held]**
- **1619 (`325M50004000040` 建築基準法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1620 (`326AC0000000183` 道路運送法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1621 (`326AC1000000238` 信用金庫法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1622 (`326M50000040055` 税理士法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1623 (`326M50000040095` 特別調達資金出納官吏事務規程 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1624 (`327AC0000000299` 輸出入取引法 → 1 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1625 (`327M50000040141` 歳入徴収官事務規程 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1626 (`329AC0000000051` ガス事業法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1627 (`329M50000400052` 航空機製造事業法施行規則 → 1 dst laws)**: accept **1**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1628 (`330CO0000000027` 鉱害賠償登録令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1629 (`331AC0000000080` 空港法 → 1 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1630 (`331AC0000000107` 消防団員等公務災害補償等責任共済等に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1631 (`331CO0000000221` 地方教育行政の組織及び運営に関する法律施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1632 (`332AC0000000055` 揮発油税法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1633 (`333AC0000000106` 企業担保法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1634 (`334AC0000000147` 国税徴収法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1635 (`334AC0000000160` 中小企業退職金共済法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1636 (`334CO0000000306` 危険物の規制に関する政令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1637 (`335CO0000000259` 放射性同位元素等の規制に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **2** (`enclosing_conditional_paren` 2). **[audit-only partition: 0 confirmed / all held]**
- **1638 (`337AC0000000150` 激甚災害に対処するための特別の財政援助等に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1639 (`337CO0000000288` 災害対策基本法施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1640 (`337CO0000000403` 激甚災害に対処するための特別の財政援助等に関する法律施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1641 (`337M50000400084` 電気用品安全法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1642 (`339AC0000000170` 電気事業法 → 2 dst laws)**: accept **2**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1643 (`339M50000010023` 商業登記規則 → 2 dst laws)**: accept **1**; strictly hold **2** (`trailing_paren_restriction` 2).
- **1644 (`339M50000800053` 船員労働安全衛生規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1645 (`339M50010000035` 漁業災害補償法施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1646 (`340AC0000000109` 砂糖及びでん粉の価格調整に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1647 (`340CO0000000321` 金融商品取引法施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1648 (`344AC0000000058` 農業振興地域の整備に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1649 (`344AC0000000084` 労働保険の保険料の徴収等に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1650 (`346AC0000000092` 勤労者財産形成促進法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1651 (`347M50002000040` 高気圧作業安全衛生規則 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec23_table_lead_in_paren_excl` 3). **[audit-only partition: 0 confirmed / all held]**
- **1652 (`348AC0000000031` 消費生活用製品安全法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1653 (`349M50000040022` 財政融資資金出納及び計算整理規則 → 2 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1654 (`349M50000400018` 経済産業省関係特定製品の技術上の基準等に関する省令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1655 (`349M50010800001` 小型漁船安全規則 → 1 dst laws)**: accept **1**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1656 (`350M50000008017` 政治資金規正法施行規則 → 1 dst laws)**: accept **1**; strictly hold **2** (`ec79_chain_final_junyo_or_cond_paren` 1, `trailing_paren_restriction` 1).
- **1657 (`351M50000008017` 石油コンビナート等における特定防災施設等及び防災組織等に関する省令 → 1 dst laws)**: accept **0**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 2). **[audit-only partition: 0 confirmed / all held]**
- **1658 (`352AC1000000096` 船員の雇用の促進に関する特別措置法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1659 (`352M50000800019` 海上衝突予防法施行規則 → 1 dst laws)**: accept **0**; strictly hold **2** (`clause_tail_limiting_paren` 2). **[audit-only partition: 0 confirmed / all held]**
- **1660 (`353M50000010055` 司法書士法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1661 (`354M50000010053` 土地家屋調査士法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1662 (`357AC1000000064` 深海底鉱業暫定措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1663 (`360M50001000025` 電気通信事業法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1664 (`361AC0000000065` プログラムの著作物に係る登録の特例に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1665 (`362M50000100049` 社会福祉士及び介護福祉士法施行規則 → 2 dst laws)**: accept **2**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1666 (`362M50000800011` 鉄道施設等検査規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1667 (`402AC0000000030` 工業所有権に関する手続等の特例に関する法律 → 2 dst laws)**: accept **0**; strictly hold **3** (`clause_tail_limiting_paren` 2, `ec79c_range_chain_final_modifier_paren` 1). **[audit-only partition: 0 confirmed / all held]**
- **1668 (`403AC0000000059` 食品等の持続的な供給を実現するための食品等事業者による事業活動の促進及び食品等の取引の適正化に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1669 (`404AC0000000051` 計量法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1670 (`404AC0000000070` 自動車から排出される窒素酸化物及び粒子状物質の特定地域における総量の削減等に関する特別措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1671 (`404AC0000000075` 絶滅のおそれのある野生動植物の種の保存に関する法律 → 1 dst laws)**: accept **0**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 2). **[audit-only partition: 0 confirmed / all held]**
- **1672 (`405CO0000000224` 公証人手数料令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1673 (`405M50000400069` 計量法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1674 (`407M50000400077` 電気事業法施行規則 → 2 dst laws)**: accept **0**; strictly hold **3** (`chain_final_korera_junyo_paren` 1, `ec23_table_lead_in_paren_excl` 1, `trailing_paren_restriction` 1). **[audit-only partition: 0 confirmed / all held]**
- **1675 (`408AC0000000045` 林業労働力の確保の促進に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1676 (`408AC0000000109` 民事訴訟法 → 1 dst laws)**: accept **1**; strictly hold **2** (`clause_tail_exclusion_paren` 2).
- **1677 (`409AC0000000081` 環境影響評価法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1678 (`409M50004000015` 密集市街地における防災街区の整備の促進に関する法律施行規則 → 2 dst laws)**: accept **1**; strictly hold **2** (`ec77_clause_tail_collective_excl_or_junyo` 1, `trailing_paren_restriction` 1).
- **1679 (`410AC0000000105` 資産の流動化に関する法律 → 2 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1680 (`410AC0000000117` 地球温暖化対策の推進に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1681 (`410AC1000000007` 特定非営利活動促進法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1682 (`410M50000100099` 感染症の予防及び感染症の患者に対する医療に関する法律施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1683 (`411AC0000000081` 住宅の品質確保の促進等に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1684 (`411AC0000000147` 無差別大量殺人行為を行った団体の規制に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1685 (`411AC1000000117` 民間資金等の活用による公共施設等の整備等の促進に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1686 (`412AC0000000117` 特定放射性廃棄物の最終処分に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1687 (`412CO0000000484` 金融サービスの提供及び利用環境の整備等に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1688 (`412M50000002132` 特定目的信託財産の計算に関する規則 → 1 dst laws)**: accept **2**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1689 (`413AC0000000093` 農林中央金庫法 → 2 dst laws)**: accept **1**; strictly hold **2** (`ec64_junyo_prefixed_compound_abbrev` 1, `ec76_conj_chain_upper_narabini_switch` 1).
- **1690 (`413AC0000000111` 特定機器に係る適合性評価手続の結果の外国との相互承認の実施に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1691 (`413AC1000000064` フロン類の使用の合理化及び管理の適正化に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1692 (`413CO0000000248` 確定拠出年金法施行令 → 2 dst laws)**: accept **1**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1693 (`413M60000200001` 農林水産省組織規則 → 1 dst laws)**: accept **0**; strictly hold **2** (`ec20_abbrev_out_of_hierarchical_scope` 2).
- **1694 (`414AC0000000066` 国際受刑者移送法 → 1 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1695 (`414AC0000000159` 独立行政法人日本学術振興会法 → 2 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1696 (`414AC0000000182` 独立行政法人水資源機構法 → 2 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1697 (`414CO0000000102` 沖縄振興特別措置法施行令 → 1 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1698 (`415AC0000000044` 中間貯蔵・環境安全事業株式会社法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1699 (`415AC0000000118` 地方独立行政法人法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1700 (`415M60000008027` 民間事業者による信書の送達に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **2** (`trailing_paren_restriction` 2).
- **1701 (`416M60000002067` 金融機能の強化のための特別措置に関する内閣府令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1702 (`416M60000400096` 鉱山保安法施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1703 (`417AC0000000024` 地域再生法 → 2 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **1704 (`417M60000040005` 電子情報処理組織を使用して処理する場合における保管金取扱規程等の特例に関する省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1705 (`417M60000110002` 心神喪失等の状態で重大な他害行為を行った者の医療及び観察等に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **2** (`clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 1).
- **1706 (`418AC0000000004` 石綿による健康被害の救済に関する法律 → 2 dst laws)**: accept **2**; strictly hold **1** (`dirty_old_lawnum_pin_only` 1).
- **1707 (`418AC0000000077` 就学前の子どもに関する教育、保育等の総合的な提供の推進に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1708 (`418AC0000000091` 高齢者、障害者等の移動等の円滑化の促進に関する法律 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1709 (`422M60000008061` 日本国憲法の改正手続に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1710 (`423M60000040020` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1711 (`425AC0000000096` 消費者の財産的被害等の集団的な回復のための民事の裁判手続の特例に関する法律 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1712 (`426AC0000000011` 地方法人税法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1713 (`426AC0000000068` 行政不服審査法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1714 (`427AC0000000042` 水銀による環境の汚染の防止に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1715 (`428M60000110003` 外国人の技能実習の適正な実施及び技能実習生の保護に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1716 (`429M60000900001` 国土交通省・厚生労働省関係住宅確保要配慮者に対する賃貸住宅の供給の促進に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1717 (`430M60000100151` 年金生活者支援給付金の支給に関する法律施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1718 (`431M60001900001` 船舶の再資源化解体の適正な実施に関する法律施行規則 → 1 dst laws)**: accept **0**; strictly hold **3** (`enclosing_conditional_paren` 3). **[audit-only partition: 0 confirmed / all held]**
- **1719 (`504AC0000000037` 環境と調和のとれた食料システムの確立のための環境負荷低減事業活動の促進等に関する法律 → 3 dst laws)**: accept **0**; strictly hold **3** (`trailing_paren_restriction` 3). **[audit-only partition: 0 confirmed / all held]**
- **1720 (`505AC0000000069` 我が国の防衛力の抜本的な強化等のために必要な財源の確保に関する特別措置法 → 2 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1721 (`506AC0000000041` 資源循環の促進のための再資源化事業等の高度化に関する法律 → 1 dst laws)**: accept **2**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1722 (`507M60000002063` 公益信託に関する法律施行規則 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec79_chain_final_junyo_or_cond_paren` 1, `enclosing_conditional_paren` 1, `trailing_paren_restriction` 1). **[audit-only partition: 0 confirmed / all held]**

## Counts and ledger integrity

- Accepted difference: **229** unique IDs (`W306-01`: 7, `W306-02`: 1, `W306-03`: 30, `W306-04`: 123, `W306-05`: 4, `W306-06`: 64; roles: `ch3_same_sent_douhou`: 2, `ch3b_same_sent_pinned_title_douhou`: 20, `ch3b_same_sent_pinned_title_douhou_conj`: 2, `ch5_ctx_def_abbrev`: 61, `ch6_pinned_official_title_conj`: 74, `self_prose`: 63, `table_self_col0`: 7; layers: `MainProvision`: 229).
- Audit-only partitions (0 confirmed / all held): **11** (`1618` 公職選挙法施行規則 0/3, `1637` 放射性同位元素等の規制に関する法律施行令 0/2, `1651` 高気圧作業安全衛生規則 0/3, `1657` 石油コンビナート等における特定防災施設等及び防災組織等に関する省令 0/2, `1659` 海上衝突予防法施行規則 0/2, `1667` 工業所有権に関する手続等の特例に関する法律 0/3, `1671` 絶滅のおそれのある野生動植物の種の保存に関する法律 0/2, `1674` 電気事業法施行規則 0/3, `1718` 船舶の再資源化解体の適正な実施に関する法律施行規則 0/3, `1719` 環境と調和のとれた食料システムの確立のための環境負荷低減事業活動の促進等に関する法律 0/3, `1722` 公益信託に関する法律施行規則 0/3); 107 adopting partitions.
- Strictly held in this wave: **71** unique IDs (`chain_final_korera_junyo_paren` 1, `clause_tail_exclusion_paren` 2, `clause_tail_limiting_paren` 8, `dirty_old_lawnum_pin_only` 1, `ec20_abbrev_out_of_hierarchical_scope` 2, `ec23_table_lead_in_paren_excl` 4, `ec64_junyo_prefixed_compound_abbrev` 1, `ec76_conj_chain_upper_narabini_switch` 14, `ec77_clause_tail_collective_excl_or_junyo` 1, `ec79_chain_final_junyo_or_cond_paren` 2, `ec79c_range_chain_final_modifier_paren` 1, `enclosing_conditional_paren` 17, `trailing_paren_restriction` 17), still `未確定` in `open306.bin` and `pending306.tsv`. No guesses, exclusions, or reclassifications.
- `pending306.tsv` / `open306.bin`: **128,877** (`pending305` 129,106 minus 229).
- `round306.bin`: **159,292** rows (`存在` 149,875 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 213 union pinned current editions (119 source + 135 destination laws, 41 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 11. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round306.lean` (`16,479,307` B) twice, independently, with exit code 0 (`Run 1: 3.2620s`, `Run 2: 2.9734s`).
