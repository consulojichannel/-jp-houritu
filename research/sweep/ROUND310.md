# Round 310 formal integration

[前次の未確定スナップショット](../../data/open309.bin) ／ [累積差分](../../data/round310.bin) ／ [今回の未確定スナップショット](../../data/open310.bin)

Formal Lean 4.12.0 proof verified (`Round310.lean` SHA-256 `40979600885e928c7f125b69495eedef4244339a6ec960c13247a5130c35df8d`, `round310.bin` SHA-256 `22e3121ed8db032f50912346d730533ba9630e58b275904a1dddfd2f12c59174`, `open310.bin` SHA-256 `838f79174e574557069de952ea72220db934f295afa1112ce947a7f3b9fa05df`, `round310heads.bin` SHA-256 `6a2b747c2379a5bdb6b85aef3c82b8981cbae1b0963cd2e88259307894cee9eb`, independent 2-run exit code 0). Parent inputs match R309 published state (`pending309.tsv` `706a6c724f4adcb2b55b939d8a648d4441fcd3317cd75623fcbe24fed6dd2a0a`, `open309.bin` `ea24d34dabb956bb546fd956bda894c5dda5a217dcec573835614ed973b5e867`, `round309.bin` `ae716f3c8905463b2548cffbaf80ceee64d5ac684c58ebacb92cbd66ab62f162`). Wave 310 (`w308_batch_plan.json` W310, the third wave of the W308..W316 series; T2_main_mid_density_low_hold, 50 source laws -> 70 destination laws, 117 union pinned current revisions with 3 intersecting; all 54 table rows strictly held: 8 EC#23 self-law table lead-in exclusion parens and 46 EC#83b cross-law table col0 rows, including the 10 CE85 rows [`592150`/`592152`/`592153`/`592156`, lead-in `次の表の上欄に掲げる公職選挙法の規定` naming the pinned official title, and `575690`/`575700`/`575725`/`575729`/`575733`/`575737`, multi-law lead-in `読み替える法令の規定` whose col0 prefix 担信法 is the def_dict abbreviation of 担保付社債信託法]) integrates **178** unconditional primary-source confirmed citations (all 178 MainProvision cross-law prose; 0 same-law + 178 cross-law; reducing remaining unconfirmed to **128,029**) across 50 formal designs (`design2032.md`–`design2081.md`, 12 audit-only designs [`2032` 医療法施行令 0/6, `2036` 朝鮮総督府交通局共済組合の本邦内にある財産の整理に関する政令 0/5, `2043` 国民年金法施行令 0/5, `2044` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律 0/5, `2048` 児童扶養手当法施行令 0/6, `2051` 信用金庫法施行令 0/5, `2052` 熱供給事業法施行令 0/6, `2062` 資産の流動化に関する法律施行令 0/6, `2063` 投資信託及び投資法人に関する法律施行令 0/5, `2071` 農水産業協同組合の金融機能の強化のための特別措置に関する命令 0/5, `2074` 刑事収容施設及び被収容者等の処遇に関する法律施行令 0/5, `2080` 日本学術会議法施行令 0/5] with 0 confirmed and all 64 citations strictly held; 38 adopting source laws -> 51 adopted destination laws): 82 `ch5_ctx_def_abbrev`, 48 `ch6_pinned_official_title_conj`, 28 `ch2_conj_chain_explicit`, 7 `ch3_same_sent_douhou_conj`, 6 `ch3b_same_sent_pinned_title_douhou`, 4 `ch3b_same_sent_pinned_title_douhou_conj`, 3 `ch3_same_sent_douhou`. Strictly held 101 citations (46 `ec83b_cross_law_table_col0_channel_unverified`, 15 `ec76_conj_chain_upper_narabini_switch`, 15 `enclosing_conditional_paren`, 8 `ec23_table_lead_in_paren_excl`, 5 `clause_tail_exclusion_paren`, 5 `ec68_time_frozen_statute`, 3 `ec20_abbrev_out_of_hierarchical_scope`, 2 `ec64_junyo_prefixed_compound_abbrev`, 1 `target_unit_missing`, 1 `trailing_paren_restriction`) remain `未確定` in `pending310.tsv` and `open310.bin` without guessing or exclusion (Japanese reasons from the 85-code `hold_reason_jp_map_w310.json`). Two further cross-law table detectors were added symmetrically and independently to both release tracks (Primary regex vs Independent string scan): the title-qualified lead-in `表の上欄に掲げる<pinned official title>の規定` and the multi-law lead-in/header (`表の上欄に掲げる法令の規定` / `読み替える法令の規定`) resolved through the col0 law prefix (official title or EC#20-scoped def_dict abbreviation; an unresolved or self-law prefix is held as EC#83b and never falls back to the self-law path); W310 has no EC#49..61 advisory and EC#81 fires 0. `egov_v2/future_wave_preflight.py` registered 33 new revisions (+70 article probes, +0 new `S:` probes) and extended 55 existing revisions (+132 article probes), bringing total registered revisions from 1,513 to **1,546** while preserving all 35 prior `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 310 preflight (`preflight_ready`, 117 edition pins, 117/117 `common_body_projections` covering all 281 W310 articles, `fixture-wave310` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 200/200 files under one-shot `compare_runs.py` with full symmetric EC#1..EC#83 + EC#79(c) guards (15 `ec76_conj_chain_upper_narabini_switch` Phase-3 first-reason holds). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **2032 (`323CO0000000326` 医療法施行令 → 1 dst laws)**: accept **0**; strictly hold **6** (`ec83b_cross_law_table_col0_channel_unverified` 6). **[audit-only partition: 0 confirmed / all held]**
- **2033 (`324CO0000000006` 教育公務員特例法施行令 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2034 (`325M50004000040` 建築基準法施行規則 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2035 (`325M50010000064` 肥料の品質の確保等に関する法律施行規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2036 (`326CO0000000040` 朝鮮総督府交通局共済組合の本邦内にある財産の整理に関する政令 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec68_time_frozen_statute` 5). **[audit-only partition: 0 confirmed / all held]**
- **2037 (`326M50000400004` 鉱業登録令施行規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2038 (`326M50000800098` 港湾法施行規則 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2039 (`326M50010000047` 漁港及び漁場の整備等に関する法律施行規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2040 (`331CO0000000319` 道路整備特別措置法施行令 → 2 dst laws)**: accept **5**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2041 (`332AC0000000026` 租税特別措置法 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **2042 (`332M50000002083` 試験研究の用に供する原子炉等の設置、運転等に関する規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2043 (`334CO0000000184` 国民年金法施行令 → 2 dst laws)**: accept **0**; strictly hold **5** (`ec83b_cross_law_table_col0_channel_unverified` 4, `enclosing_conditional_paren` 1). **[audit-only partition: 0 confirmed / all held]**
- **2044 (`335AC0000000145` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec76_conj_chain_upper_narabini_switch` 5). **[audit-only partition: 0 confirmed / all held]**
- **2045 (`335M50000400034` 実用新案登録令施行規則 → 1 dst laws)**: accept **4**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2046 (`335M50000400035` 意匠登録令施行規則 → 1 dst laws)**: accept **5**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2047 (`335M50000400036` 商標登録令施行規則 → 2 dst laws)**: accept **6**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2048 (`336CO0000000405` 児童扶養手当法施行令 → 2 dst laws)**: accept **0**; strictly hold **6** (`ec76_conj_chain_upper_narabini_switch` 1, `enclosing_conditional_paren` 5). **[audit-only partition: 0 confirmed / all held]**
- **2049 (`341M50000002037` 核燃料物質の加工の事業に関する規則 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **2050 (`343CO0000000014` 液化石油ガスの保安の確保及び取引の適正化に関する法律施行令 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **2051 (`343CO0000000142` 信用金庫法施行令 → 3 dst laws)**: accept **0**; strictly hold **5** (`ec64_junyo_prefixed_compound_abbrev` 1, `ec83b_cross_law_table_col0_channel_unverified` 4). **[audit-only partition: 0 confirmed / all held]**
- **2052 (`347CO0000000420` 熱供給事業法施行令 → 1 dst laws)**: accept **0**; strictly hold **6** (`ec83b_cross_law_table_col0_channel_unverified` 6). **[audit-only partition: 0 confirmed / all held]**
- **2053 (`353M50000800072` 核燃料物質等車両運搬規則 → 1 dst laws)**: accept **5**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **2054 (`357M50000040010` 銀行法施行規則 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **2055 (`360M50000002007` 湖沼水質保全特別措置法施行規則 → 2 dst laws)**: accept **2**; strictly hold **4** (`clause_tail_exclusion_paren` 4).
- **2056 (`360M50000008028` 住民基本台帳の一部の写しの閲覧並びに住民票の写し等及び除票の写し等の交付に関する省令 → 1 dst laws)**: accept **5**; strictly hold **1** (`trailing_paren_restriction` 1).
- **2057 (`360M50400000001` 風俗営業等の規制及び業務の適正化等に関する法律施行規則 → 5 dst laws)**: accept **6**; strictly hold **1** (`ec20_abbrev_out_of_hierarchical_scope` 1).
- **2058 (`403M50400000004` 暴力団員による不当な行為の防止等に関する法律施行規則 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **2059 (`403M50400000006` 審査専門委員に関する規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **2060 (`406M50000100063` 中国残留邦人等の円滑な帰国の促進並びに永住帰国した中国残留邦人等及び特定配偶者の自立の支援に関する法律施行規則 → 2 dst laws)**: accept **5**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2061 (`410AC0000000105` 資産の流動化に関する法律 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **2062 (`412CO0000000479` 資産の流動化に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **6** (`ec83b_cross_law_table_col0_channel_unverified` 6). **[audit-only partition: 0 confirmed / all held]**
- **2063 (`412CO0000000480` 投資信託及び投資法人に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec83b_cross_law_table_col0_channel_unverified` 5). **[audit-only partition: 0 confirmed / all held]**
- **2064 (`413AC0000000147` 地方公共団体の議会の議員及び長の選挙に係る電磁的記録式投票機を用いて行う投票方法等の特例に関する法律 → 1 dst laws)**: accept **1**; strictly hold **4** (`ec83b_cross_law_table_col0_channel_unverified` 4).
- **2065 (`414CO0000000190` 都市再生特別措置法施行令 → 3 dst laws)**: accept **2**; strictly hold **3** (`ec76_conj_chain_upper_narabini_switch` 1, `ec83b_cross_law_table_col0_channel_unverified` 1, `target_unit_missing` 1).
- **2066 (`414M60001000029` 土壌汚染対策法施行規則 → 2 dst laws)**: accept **4**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **2067 (`414M60400000011` 国家公安委員会関係自動車運転代行業の業務の適正化に関する法律施行規則 → 5 dst laws)**: accept **6**; strictly hold **1** (`ec20_abbrev_out_of_hierarchical_scope` 1).
- **2068 (`415AC0000000040` 法科大学院への裁判官及び検察官その他の一般職の国家公務員の派遣に関する法律 → 2 dst laws)**: accept **3**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **2069 (`416CO0000000398` 景観法施行令 → 5 dst laws)**: accept **5**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2070 (`416M60000002067` 金融機能の強化のための特別措置に関する内閣府令 → 2 dst laws)**: accept **2**; strictly hold **3** (`ec23_table_lead_in_paren_excl` 3).
- **2071 (`416M60000202007` 農水産業協同組合の金融機能の強化のための特別措置に関する命令 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec23_table_lead_in_paren_excl` 5). **[audit-only partition: 0 confirmed / all held]**
- **2072 (`416M60400000023` 確認事務の委託の手続等に関する規則 → 5 dst laws)**: accept **6**; strictly hold **1** (`ec20_abbrev_out_of_hierarchical_scope` 1).
- **2073 (`417CO0000000298` 物資の流通の効率化に関する法律施行令 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **2074 (`418CO0000000192` 刑事収容施設及び被収容者等の処遇に関する法律施行令 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec83b_cross_law_table_col0_channel_unverified` 5). **[audit-only partition: 0 confirmed / all held]**
- **2075 (`426M60000800033` 国土交通省関係国家戦略特別区域法施行規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **2076 (`427AC0000000033` 令和三年東京オリンピック競技大会・東京パラリンピック競技大会特別措置法 → 2 dst laws)**: accept **4**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2077 (`427AC0000000034` 平成三十一年ラグビーワールドカップ大会特別措置法 → 2 dst laws)**: accept **4**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2078 (`431AC0000000018` 令和七年に開催される国際博覧会の準備及び運営のために必要な特別措置に関する法律 → 2 dst laws)**: accept **4**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2079 (`503CO0000000137` 過疎地域の持続的発展の支援に関する特別措置法施行令 → 1 dst laws)**: accept **3**; strictly hold **3** (`ec76_conj_chain_upper_narabini_switch` 3).
- **2080 (`507CO0000000299` 日本学術会議法施行令 → 1 dst laws)**: accept **0**; strictly hold **5** (`ec83b_cross_law_table_col0_channel_unverified` 5). **[audit-only partition: 0 confirmed / all held]**
- **2081 (`507M60000100003` 国立健康危機管理研究機構の業務運営、財務及び会計並びに人事管理に関する省令 → 6 dst laws)**: accept **4**; strictly hold **2** (`ec64_junyo_prefixed_compound_abbrev` 1, `ec76_conj_chain_upper_narabini_switch` 1).

## Counts and ledger integrity

- Accepted difference: **178** unique IDs (`W310-03`: 29, `W310-04`: 135, `W310-06`: 14; roles: `ch2_conj_chain_explicit`: 28, `ch3_same_sent_douhou`: 3, `ch3_same_sent_douhou_conj`: 7, `ch3b_same_sent_pinned_title_douhou`: 6, `ch3b_same_sent_pinned_title_douhou_conj`: 4, `ch5_ctx_def_abbrev`: 82, `ch6_pinned_official_title_conj`: 48; layers: `MainProvision`: 178).
- Audit-only partitions (0 confirmed / all held): **12** (`2032` 医療法施行令 0/6, `2036` 朝鮮総督府交通局共済組合の本邦内にある財産の整理に関する政令 0/5, `2043` 国民年金法施行令 0/5, `2044` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律 0/5, `2048` 児童扶養手当法施行令 0/6, `2051` 信用金庫法施行令 0/5, `2052` 熱供給事業法施行令 0/6, `2062` 資産の流動化に関する法律施行令 0/6, `2063` 投資信託及び投資法人に関する法律施行令 0/5, `2071` 農水産業協同組合の金融機能の強化のための特別措置に関する命令 0/5, `2074` 刑事収容施設及び被収容者等の処遇に関する法律施行令 0/5, `2080` 日本学術会議法施行令 0/5); 38 adopting partitions.
- Strictly held in this wave: **101** unique IDs (`clause_tail_exclusion_paren` 5, `ec20_abbrev_out_of_hierarchical_scope` 3, `ec23_table_lead_in_paren_excl` 8, `ec64_junyo_prefixed_compound_abbrev` 2, `ec68_time_frozen_statute` 5, `ec76_conj_chain_upper_narabini_switch` 15, `ec83b_cross_law_table_col0_channel_unverified` 46, `enclosing_conditional_paren` 15, `target_unit_missing` 1, `trailing_paren_restriction` 1), still `未確定` in `open310.bin` and `pending310.tsv`. No guesses, exclusions, or reclassifications.
- `pending310.tsv` / `open310.bin`: **128,029** (`pending309` 128,207 minus 178).
- `round310.bin`: **160,140** rows (`存在` 150,723 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 117 union pinned current editions (50 source + 70 destination laws, 3 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 12. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round310.lean` (`16,543,731` B) twice, independently, with exit code 0 (`Run 1: 3.0623s`, `Run 2: 2.9861s`).
