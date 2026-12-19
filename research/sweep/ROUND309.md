# Round 309 formal integration

[前次の未確定スナップショット](../../data/open308.bin) ／ [累積差分](../../data/round309.bin) ／ [今回の未確定スナップショット](../../data/open309.bin)

Formal Lean 4.12.0 proof verified (`Round309.lean` SHA-256 `aff5daff4d617d64fa5499a08fefd36c69456465063dc4aeda1f84ae6a0a32a5`, `round309.bin` SHA-256 `ae716f3c8905463b2548cffbaf80ceee64d5ac684c58ebacb92cbd66ab62f162`, `open309.bin` SHA-256 `ea24d34dabb956bb546fd956bda894c5dda5a217dcec573835614ed973b5e867`, `round309heads.bin` SHA-256 `73803e83e456d90dde539cf392dc7ce50b1ff776d137894a31076c9f5903ea38`, independent 2-run exit code 0). Parent inputs match R308 published state (`pending308.tsv` `050c827d3173c8ddbe14a032ac328deb5ecc8f82d38c414d574c4d13418afe13`, `open308.bin` `1dc004d6e490740dbbad480954138848ad0870576db9af5d791e4e4593a6b3c2`, `round308.bin` `a61bf006d9969518a81a60f12ce3e652ae06d8ab3ed88b2cfa5905fe788c090f`). Wave 309 (`w308_batch_plan.json` W309, the second wave of the W308..W316 series; T2_main_mid_density_low_hold, 30 source laws -> 46 destination laws, 75 union pinned current revisions with 1 intersecting; all 11 table rows strictly held: 8 EC#23 self-law table lead-in exclusion parens and 3 EC#83b cross-law table col0 rows [`840976`/`840998`/`841000`, new W309 channel `x2_qual_def_dict_title_pinned_opening` whose lead-in `次の表の上欄に掲げる法の規定` qualifies the def_dict abbreviation 法 = 年金生活者支援給付金法]) integrates **217** unconditional primary-source confirmed citations (all 217 MainProvision cross-law prose; 0 same-law + 217 cross-law; reducing remaining unconfirmed to **128,207**) across 30 formal designs (`design2002.md`–`design2031.md`, 4 audit-only designs [design2005 調理師法施行令, design2006 国民健康保険法施行令, design2013 特別児童扶養手当等の支給に関する法律施行令, design2026 高齢者の医療の確保に関する法律施行令] with 0 confirmed and all 37 citations strictly held; 26 adopting source laws -> 40 adopted destination laws): 143 `ch5_ctx_def_abbrev`, 41 `ch6_pinned_official_title_conj`, 13 `ch2_conj_chain_explicit`, 6 `ch3_same_sent_douhou_conj`, 6 `ch4_same_sent_inline_abbrev_conj`, 3 `ch3b_same_sent_pinned_title_douhou`, 3 `ch3b_same_sent_pinned_title_douhou_conj`, 2 `ch3_same_sent_douhou`. Strictly held 67 citations (34 `enclosing_conditional_paren`, 9 `clause_tail_exclusion_paren`, 8 `ec23_table_lead_in_paren_excl`, 7 `clause_tail_limiting_paren`, 3 `ec76_conj_chain_upper_narabini_switch`, 3 `ec83b_cross_law_table_col0_channel_unverified`, 1 `ec20_abbrev_out_of_hierarchical_scope`, 1 `ec64_junyo_prefixed_compound_abbrev`, 1 `ec79_chain_final_junyo_or_cond_paren`) remain `未確定` in `pending309.tsv` and `open309.bin` without guessing or exclusion (Japanese reasons from the 85-code `hold_reason_jp_map_w309.json`). The qualified table lead-in detection (`表の上欄に掲げる<略称>の規定` resolved through the EC#20-scoped def_dict to another pinned law => cross-law table => EC#83b) was added symmetrically and independently to both release tracks (regex vs string scan); W309 has no EC#49..61 advisory and EC#81 fires 0. `egov_v2/future_wave_preflight.py` registered 24 new revisions (+71 article probes, +0 new `S:` probes) and extended 38 existing revisions (+111 article probes), bringing total registered revisions from 1,489 to **1,513** while preserving all 35 prior `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 309 preflight (`preflight_ready`, 75 edition pins, 75/75 `common_body_projections` covering all 248 W309 articles, `fixture-wave309` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 120/120 files under one-shot `compare_runs.py` with full symmetric EC#1..EC#83 + EC#79(c) guards (3 `ec76_conj_chain_upper_narabini_switch`, 1 `ec79_chain_final_junyo_or_cond_paren` Phase-3 first-reason holds). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **2002 (`324M50010000075` 土地改良法施行規則 → 2 dst laws)**: accept **10**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **2003 (`325M50000100021` 生活保護法施行規則 → 2 dst laws)**: accept **9**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2004 (`327M50010000079` 農地法施行規則 → 3 dst laws)**: accept **6**; strictly hold **3** (`clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 2).
- **2005 (`333CO0000000303` 調理師法施行令 → 1 dst laws)**: accept **0**; strictly hold **8** (`ec23_table_lead_in_paren_excl` 8). **[audit-only partition: 0 confirmed / all held]**
- **2006 (`333CO0000000362` 国民健康保険法施行令 → 1 dst laws)**: accept **0**; strictly hold **10** (`enclosing_conditional_paren` 10). **[audit-only partition: 0 confirmed / all held]**
- **2007 (`333M50000400118` 工業用水道事業法施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2008 (`337CO0000000324` 電気用品安全法施行令 → 1 dst laws)**: accept **4**; strictly hold **4** (`clause_tail_exclusion_paren` 2, `clause_tail_limiting_paren` 2).
- **2009 (`339CO0000000029` 組合等登記令 → 3 dst laws)**: accept **11**; strictly hold **0** (none).
- **2010 (`346M50000100035` 廃棄物の処理及び清掃に関する法律施行規則 → 2 dst laws)**: accept **7**; strictly hold **3** (`clause_tail_exclusion_paren` 1, `clause_tail_limiting_paren` 1, `ec79_chain_final_junyo_or_cond_paren` 1).
- **2011 (`346M50000500001` 大気汚染防止法施行規則 → 1 dst laws)**: accept **7**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 1, `enclosing_conditional_paren` 1).
- **2012 (`349CO0000000048` 消費生活用製品安全法施行令 → 1 dst laws)**: accept **6**; strictly hold **4** (`clause_tail_exclusion_paren` 2, `clause_tail_limiting_paren` 2).
- **2013 (`350CO0000000207` 特別児童扶養手当等の支給に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **9** (`enclosing_conditional_paren` 9). **[audit-only partition: 0 confirmed / all held]**
- **2014 (`352CO0000000260` 沖縄県の区域内における位置境界不明地域内の各筆の土地の位置境界の明確化等に関する特別措置法施行令 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **2015 (`354CO0000000267` エネルギーの使用の合理化及び非化石エネルギーへの転換等に関する法律施行令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **2016 (`357M50000040013` 長期信用銀行法施行規則 → 4 dst laws)**: accept **7**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2017 (`361CO0000000095` 労働者派遣事業の適正な運営の確保及び派遣労働者の保護等に関する法律施行令 → 2 dst laws)**: accept **5**; strictly hold **3** (`clause_tail_exclusion_paren` 3).
- **2018 (`403AC0000000059` 食品等の持続的な供給を実現するための食品等事業者による事業活動の促進及び食品等の取引の適正化に関する法律 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2019 (`405M50000040010` 協同組合による金融事業に関する法律施行規則 → 5 dst laws)**: accept **12**; strictly hold **1** (`ec64_junyo_prefixed_compound_abbrev` 1).
- **2020 (`405M50000240001` 農業協同組合及び農業協同組合連合会の信用事業に関する命令 → 5 dst laws)**: accept **11**; strictly hold **0** (none).
- **2021 (`407M50400000010` 古物営業法施行規則 → 6 dst laws)**: accept **8**; strictly hold **1** (`ec20_abbrev_out_of_hierarchical_scope` 1).
- **2022 (`409CO0000000020` 高圧ガス保安法施行令 → 1 dst laws)**: accept **10**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2023 (`411M50000400048` エネルギー管理講習に関する規則 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **2024 (`413M60000202016` 農林中央金庫法施行規則 → 6 dst laws)**: accept **12**; strictly hold **0** (none).
- **2025 (`415M600017C0001` 遺伝子組換え生物等の使用等の規制による生物の多様性の確保に関する法律施行規則 → 1 dst laws)**: accept **6**; strictly hold **2** (`clause_tail_limiting_paren` 1, `ec76_conj_chain_upper_narabini_switch` 1).
- **2026 (`419CO0000000318` 高齢者の医療の確保に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **10** (`enclosing_conditional_paren` 10). **[audit-only partition: 0 confirmed / all held]**
- **2027 (`424AC0000000025` 福島復興再生特別措置法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2028 (`429AC0000000035` 農業競争力強化支援法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2029 (`430CO0000000364` 年金生活者支援給付金の支給に関する法律施行令 → 1 dst laws)**: accept **10**; strictly hold **3** (`ec83b_cross_law_table_col0_channel_unverified` 3).
- **2030 (`504M60400000004` 大型自動車免許の欠格事由等の特例に係る教習の課程の指定に関する規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **2031 (`506M60004742001` 預貯金者の意思に基づく個人番号の利用による預貯金口座の管理等に関する法律施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **217** unique IDs (`W309-03`: 8, `W309-04`: 196, `W309-06`: 13; roles: `ch2_conj_chain_explicit`: 13, `ch3_same_sent_douhou`: 2, `ch3_same_sent_douhou_conj`: 6, `ch3b_same_sent_pinned_title_douhou`: 3, `ch3b_same_sent_pinned_title_douhou_conj`: 3, `ch4_same_sent_inline_abbrev_conj`: 6, `ch5_ctx_def_abbrev`: 143, `ch6_pinned_official_title_conj`: 41; layers: `MainProvision`: 217).
- Audit-only partitions (0 confirmed / all held): **4** (`2005` 調理師法施行令 0/8, `2006` 国民健康保険法施行令 0/10, `2013` 特別児童扶養手当等の支給に関する法律施行令 0/9, `2026` 高齢者の医療の確保に関する法律施行令 0/10); 26 adopting partitions.
- Strictly held in this wave: **67** unique IDs (`clause_tail_exclusion_paren` 9, `clause_tail_limiting_paren` 7, `ec20_abbrev_out_of_hierarchical_scope` 1, `ec23_table_lead_in_paren_excl` 8, `ec64_junyo_prefixed_compound_abbrev` 1, `ec76_conj_chain_upper_narabini_switch` 3, `ec79_chain_final_junyo_or_cond_paren` 1, `ec83b_cross_law_table_col0_channel_unverified` 3, `enclosing_conditional_paren` 34), still `未確定` in `open309.bin` and `pending309.tsv`. No guesses, exclusions, or reclassifications.
- `pending309.tsv` / `open309.bin`: **128,207** (`pending308` 128,424 minus 217).
- `round309.bin`: **159,962** rows (`存在` 150,545 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 75 union pinned current editions (30 source + 46 destination laws, 1 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 4. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round309.lean` (`16,535,142` B) twice, independently, with exit code 0 (`Run 1: 3.2011s`, `Run 2: 3.1422s`).
