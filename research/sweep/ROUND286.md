# Round 286 formal integration

[前次の未確定スナップショット](../../data/open285.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/76d4e7d42687975ddd09d100c81439a18b0aafb8/data/round286.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/76d4e7d42687975ddd09d100c81439a18b0aafb8/data/open286.bin)

Formal Lean 4.12.0 proof verified (`Round286.lean` SHA-256 `f9d45c2f145d41bbd964065d0a3167c4a64da4e716c0751331cf6f7dcfde3f1f`, `round286.bin` SHA-256 `ad3c235a5d134d6e5e05f6883e1458f76f7f706c712322ddc12c18d91cbbd1af`, `open286.bin` SHA-256 `6f3d06283e27f101d7c35a5f73cc7821ebdb81e2151b69b6fdfc711c1ce66378`, `round286heads.bin` SHA-256 `9bd2390d3fa54afdf03b81338616ff390fa091186de6063d4b59d8b4909bc744`, independent 2-run exit code 0). Parent inputs match R285 published state (`pending285.tsv` `db0451022ed6cf1367ae70fa99dcfc69d01267f1c540da3cf7c26241f2577fb3`, `open285.bin` `1ecaf68359d23819b51b630d683054a9bcedb9be86b358d412346cd5f6850034`, `round285.bin` `3e681e79f97c465293ea7b24156772d6c9352402b8e17c4a4a3dc0883490d1f0`). Wave 286 integrates 146 unconditional primary-source confirmed citations across 54 formal designs (`design685.md`–`design738.md`, incl. 5 zero-confirmed audit-only designs `design703.md` / `design706.md` / `design710.md` / `design714.md` / `design737.md`; 49 adopting source laws -> 58 adopted destination laws within 107 union pinned current revisions; MainProvision 117 + original SupplProvision 29): 76 cross-law 3-column yomikae table upper-column citations (75 MainProvision + 1 original SupplProvision `JP261214-784607`), 64 cross-law prose citations (41 MainProvision + 23 original SupplProvision), and 6 self-law citations (1 MainProvision `JP261214-030529` + 5 original SupplProvision definition-scope citations). Strictly held 19 citations (7 `ec18_reversion_or_transitional_source`, 3 `enclosing_conditional_paren` incl. original SupplProvision `JP261214-881845`, 3 `trailing_paren_restriction`, 3 `clause_tail_exclusion_paren`, 1 `col1_unbalanced_paren_fragment`, 1 `col1_generic_short_phrase`, 1 `dirty_old_lawnum_pin_only` original SupplProvision `JP261214-547423`) remain `未確定` in `pending286.tsv` and `open286.bin` without guessing or exclusion. Eighty-six newly required Wave 286 revision probes and 18 extended existing revision probes (including 18 revisions / 23 `S:<art>` original-`SupplProvision` probes) were registered in `egov_v2/future_wave_preflight.py` (total 322 revisions, 33 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 286 preflight (`preflight_ready`, 107 edition pins, 107/107 `common_body_projections` incl. 23/23 `S:` original SupplProvision, `fixture-wave286` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 216/216 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **685 (`323AC0000000025` 金融商品取引法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **686 (`323CO0000000326` 医療法施行令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **687 (`323M40000100050` 医療法施行規則 → 1 dst laws) [SupplProvision]**: accept **2**; strictly hold **0** (none).
- **688 (`323M40000800032` 船員職業安定法施行規則 → 3 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **689 (`324M50037D82001` 産業標準化法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **690 (`325AC0000000226` 地方税法 → 1 dst laws) [SupplProvision]**: accept **2**; strictly hold **0** (none).
- **691 (`325CO0000000245` 地方税法施行令 → 3 dst laws) [SupplProvision]**: accept **9**; strictly hold **0** (none).
- **692 (`325M50000100021` 生活保護法施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **693 (`328CO0000000425` 私立学校教職員共済法施行令 → 1 dst laws)**: accept **14**; strictly hold **0** (none).
- **694 (`329AC0000000061` 関税法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **695 (`329CO0000000110` 厚生年金保険法施行令 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **696 (`331CO0000000221` 地方教育行政の組織及び運営に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **697 (`332M50000100015` 保険医療機関及び保険医療養担当規則 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **698 (`333M50000040054` 国家公務員共済組合法施行規則 → 2 dst laws) [SupplProvision]**: accept **3**; strictly hold **1** (`col1_unbalanced_paren_fragment` 1).
- **699 (`334CO0000000184` 国民年金法施行令 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **700 (`337M5000008A001` 地方公務員等共済組合法施行規程 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **701 (`337M50004000003` 宅地造成及び特定盛土等規制法施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **702 (`343CO0000000142` 信用金庫法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **703 (`343CO0000000204` 小笠原諸島の復帰に伴う厚生省関係法令の適用の暫定措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **4** (`ec18_reversion_or_transitional_source` 4).
- **704 (`345M50000040022` 国際通貨基金への加盟に伴う国際通貨基金通貨代用証券の発行等に関する省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **705 (`345M50000400097` ガス事業法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **706 (`347CO0000000187` 沖縄の復帰に伴う防衛庁関係法令の適用の特別措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **3** (`ec18_reversion_or_transitional_source` 3).
- **707 (`347M50000400143` 熱供給事業法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **708 (`350M50002000003` 雇用保険法施行規則 → 2 dst laws) [SupplProvision]**: accept **2**; strictly hold **0** (none).
- **709 (`404CO0000000304` 産業廃棄物の処理に係る特定施設の整備の促進に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **1** (`trailing_paren_restriction` 1).
- **710 (`404M50000100061` 看護師等の人材確保の促進に関する法律施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **3** (`clause_tail_exclusion_paren` 3).
- **711 (`405CO0000000328` 水産業協同組合法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **712 (`407CO0000000425` 保険業法施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **713 (`408M50000400064` 工業所有権の手数料等を現金により納付する場合における手続に関する省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **714 (`410CO0000000412` 介護保険法施行令 → 1 dst laws) [SupplProvision] [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`dirty_old_lawnum_pin_only` 1).
- **715 (`412AC0000000101` 金融サービスの提供及び利用環境の整備等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **716 (`413AC0100000031` 配偶者からの暴力の防止及び被害者の保護等に関する法律 → 1 dst laws)**: accept **13**; strictly hold **0** (none).
- **717 (`415CO0000000507` 個人情報の保護に関する法律施行令 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **718 (`415CO0000000556` 独立行政法人労働者健康安全機構法施行令 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **719 (`417M60001200002` 特定外来生物による生態系等に係る被害の防止に関する法律施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **720 (`418CO0000000010` 障害者の日常生活及び社会生活を総合的に支援するための法律施行令 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **721 (`418CO0000000379` 高齢者、障害者等の移動等の円滑化の促進に関する法律施行令 → 3 dst laws)**: accept **2**; strictly hold **1** (`trailing_paren_restriction` 1).
- **722 (`418M60000100019` 障害者の日常生活及び社会生活を総合的に支援するための法律施行規則 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **723 (`419AC0000000023` 特別会計に関する法律 → 1 dst laws) [SupplProvision]**: accept **2**; strictly hold **0** (none).
- **724 (`419AC0000000104` 社会保障協定の実施に伴う厚生年金保険法等の特例等に関する法律 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **725 (`420AC0000000033` 中小企業における経営の承継の円滑化に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **726 (`420M60000100002` 社会保障協定の実施に伴う国民年金法施行規則及び厚生年金保険法施行規則の特例等に関する省令 → 1 dst laws) [SupplProvision]**: accept **2**; strictly hold **0** (none).
- **727 (`420M60001600001` 農林漁業有機物資源のバイオ燃料の原材料としての利用の促進に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **728 (`423M60001000033` 平成二十三年三月十一日に発生した東北地方太平洋沖地震に伴う原子力発電所の事故により放出された放射性物質による環境の汚染への対処に関する特別措置法施行規則 → 2 dst laws)**: accept **2**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **729 (`425AC0000000098` 産業競争力強化法 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **730 (`426CO0000000324` 内水面漁業の振興に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **1** (`col1_generic_short_phrase` 1).
- **731 (`426M60000002039` 特定教育・保育施設及び特定地域型保育事業並びに特定子ども・子育て支援施設等の運営に関する基準 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **732 (`426M60000002044` 子ども・子育て支援法施行規則 → 1 dst laws) [SupplProvision]**: accept **4**; strictly hold **0** (none).
- **733 (`426M60000100061` 家庭的保育事業等の設備及び運営に関する基準 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **734 (`427M60000800058` 国土交通省関係地域再生法施行規則 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **735 (`505AC0000000067` 性的な姿態を撮影する行為等の処罰及び押収物に記録された性的な姿態の影像に係る電磁的記録の消去等に関する法律 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **736 (`506AC0000000037` 脱炭素成長型経済構造への円滑な移行のための低炭素水素等の供給及び利用の促進に関する法律 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **737 (`507M60000002063` 公益信託に関する法律施行規則 → 1 dst laws) [SupplProvision] [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **738 (`507M60001000022` 資源循環の促進のための再資源化事業等の高度化に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **146** unique IDs (`W286-01`: 76, `W286-03`: 4, `W286-04`: 38, `W286-06`: 28; roles: `ch2_conj_chain_explicit`: 41, `cross_prose_suppl`: 23, `cross_table_col0`: 75, `cross_table_suppl`: 1, `self_prose`: 1, `self_suppl_def`: 5; layers: `MainProvision`: 117, `SupplProvision`: 29).
- Strictly held in this wave: **19** unique IDs (`clause_tail_exclusion_paren` 3, `col1_generic_short_phrase` 1, `col1_unbalanced_paren_fragment` 1, `dirty_old_lawnum_pin_only` 1, `ec18_reversion_or_transitional_source` 7, `enclosing_conditional_paren` 3, `trailing_paren_restriction` 3), still `未確定` in `open286.bin` and `pending286.tsv`. No guesses, exclusions, or reclassifications.
- `pending286.tsv` / `open286.bin`: **133,748** (`pending285` 133,894 minus 146).
- `round286.bin`: **154,421** rows (`存在` 145,004 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 107 union pinned current editions (54 source + 62 destination, 9 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Five audit-only partitions (`design703.md`, `design706.md`, `design710.md`, `design714.md`, `design737.md`) contribute 0 rows to `round286.bin` and retain all 12 of their held IDs in `pending286.tsv` / `open286.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round286.lean` (`16,112,383` B) twice, independently, with exit code 0 (`Run 1: 4.8344s`, `Run 2: 2.9961s`).
