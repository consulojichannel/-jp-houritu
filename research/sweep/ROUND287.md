# Round 287 formal integration

[前次の未確定スナップショット](../../data/open286.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/round287.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/open287.bin)

Formal Lean 4.12.0 proof verified (`Round287.lean` SHA-256 `d254f78843ef1040e1d1a52bea441abd23cb8f7204844813f529231486a5ec0d`, `round287.bin` SHA-256 `b609ac8d32583c41f8fbc7b26d52422cafec8a4d738bed77f3c4c9a89049a91e`, `open287.bin` SHA-256 `40ff19a300ae737441b43021b55189aa8027c2b9783a68f974d9c68126f0a1da`, `round287heads.bin` SHA-256 `9d4c991f18efed7662d43ca1bb984709b41d831354563b7c2b4f8a671523c655`, independent 2-run exit code 0). Parent inputs match R286 published state (`pending286.tsv` `0aff4f6633e48b86b40c9829da405c8486759dc844f7ced148f1cf53645c586a`, `open286.bin` `6f3d06283e27f101d7c35a5f73cc7821ebdb81e2151b69b6fdfc711c1ce66378`, `round286.bin` `ad3c235a5d134d6e5e05f6883e1458f76f7f706c712322ddc12c18d91cbbd1af`). Wave 287 integrates 249 unconditional primary-source confirmed citations across 66 formal designs (`design739.md`–`design804.md`, incl. 11 zero-confirmed audit-only designs `design745/762/765/766/767/769/774/784/785/794/800.md`; 55 adopting source laws -> 121 adopted destination laws within 202 union pinned current revisions; MainProvision 100%): 208 explicit LawNum conjunction-chain citations (`ch2_conj_chain_explicit`), 17 pinned official-title conjunction citations (`ch6_pinned_official_title_conj`), 17 same-sentence douhou citations (`ch3_same_sent_douhou` 16 + `ch3_same_sent_douhou_conj` 1), and 7 EC#20-verified contextual-abbreviation citations (`ch5_ctx_def_abbrev`). Strictly held 34 citations (16 `ec18_reversion_or_transitional_source`, 11 `enclosing_conditional_paren`, 2 `trailing_paren_restriction`, 2 `clause_tail_exclusion_paren`, 2 `ec21_fiscal_year_bounded`, 1 `clause_tail_limiting_paren`) remain `未確定` in `pending287.tsv` and `open287.bin` without guessing or exclusion. One hundred fifty-three newly required Wave 287 revision probes and 43 extended existing revision probes (0 new `S:` probes; all 33 prior `S:` probes preserved) were registered in `egov_v2/future_wave_preflight.py` (total 475 revisions; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 287 preflight (`preflight_ready`, 202 edition pins, 202/202 `common_body_projections` incl. 7 existing shared `S:` probes, `fixture-wave287` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 264/264 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **739 (`212M10000808000` 軌道法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **740 (`215AC0000000060` 大正十五年法律第六十号（暴力行為等処罰ニ関スル法律） → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **741 (`322M40002000012` 職業安定法施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **742 (`323AC0000000130` 船員職業安定法 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **743 (`324CO0000000006` 教育公務員特例法施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **744 (`325AC0000000226` 地方税法 → 8 dst laws)**: accept **8**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **745 (`326M50000100028` 社会福祉法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **746 (`327AC0100000204` 道路交通事業抵当法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **747 (`327M50010000079` 農地法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **748 (`328CO0000000242` 職業安定法施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **749 (`328CO0000000322` 元南西諸島官公署職員等の身分、恩給等の特別措置に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **750 (`328M50000002067` 恩給給与細則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **751 (`329AC0000000165` 自衛隊法 → 8 dst laws)**: accept **11**; strictly hold **0** (none).
- **752 (`329CO0000000128` 日本国における国際連合の軍隊の地位に関する協定の実施に伴う所得税法等の臨時特例に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **753 (`329M50000002023` 地方税法施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **754 (`332AC0000000026` 租税特別措置法 → 10 dst laws)**: accept **12**; strictly hold **0** (none).
- **755 (`332AC0000000115` 国の庁舎等の使用調整等に関する特別措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **756 (`332CO0000000188` 特定多目的ダム法施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **757 (`332M50000040015` 租税特別措置法施行規則 → 8 dst laws)**: accept **14**; strictly hold **0** (none).
- **758 (`333M50000040045` 特別調達資金債権管理事務取扱規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **759 (`336AC0000000148` 原子力損害賠償補償契約に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **760 (`336CO0000000258` 後進地域の開発に関する公共事業に係る国の負担割合の特例に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **761 (`337CO0000000288` 災害対策基本法施行令 → 4 dst laws)**: accept **12**; strictly hold **0** (none).
- **762 (`340CO0000000317` 昭和四十年度における旧令による共済組合等からの年金受給者のための特別措置法等の規定による年金の額の改定に関する法律施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **763 (`341AC0000000114` 首都圏、近畿圏及び中部圏の近郊整備地帯等の整備のための国の財政上の特別措置に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **764 (`342AC0000000081` 住民基本台帳法 → 4 dst laws)**: accept **12**; strictly hold **0** (none).
- **765 (`343CO0000000212` 小笠原諸島の復帰に伴う村の設置及び現地における行政機関の設置等に関する政令 → 2 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **766 (`347CO0000000160` 沖縄の復帰に伴う地方税関係以外の自治省関係法令の適用の特別措置等に関する政令 → 2 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **767 (`347CO0000000169` 沖縄弁護士に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **768 (`347CO0000000284` 公有地の拡大の推進に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **769 (`347M50000080028` 沖縄の復帰に伴う文部省関係省令の適用の特別措置等に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **770 (`349M50000800035` 港湾計画の基本的な事項に関する基準を定める省令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **771 (`357M50000040013` 長期信用銀行法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **772 (`357M50000040015` 信用金庫法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **773 (`357M50000040030` 国債の発行等に関する省令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **774 (`403M50000040006` 法人臨時特別税に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec21_fiscal_year_bounded` 2).
- **775 (`404M50000040015` 法人特別税法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **776 (`405CO0000000019` ゴルフ場等に係る会員契約の適正化に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **777 (`407CO0000000098` 主要食糧の需給及び価格の安定に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **778 (`408AC0000000085` 特定非常災害の被害者の権利利益の保全等を図るための特別措置に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`trailing_paren_restriction` 1).
- **779 (`408CO0000000018` 中国残留邦人等の円滑な帰国の促進並びに永住帰国した中国残留邦人等及び特定配偶者の自立の支援に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **780 (`411AC0000000224` 国と民間企業との間の人事交流に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **781 (`411M50000040006` 政府資金調達事務取扱規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **782 (`412CO0000000289` 食料・農業・農村政策審議会令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **783 (`414CO0000000190` 都市再生特別措置法施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **784 (`415CO0000000480` 独立行政法人大学評価・学位授与機構法の施行に伴う経過措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **785 (`415CO0000000482` 独立行政法人メディア教育開発センター法の施行に伴う経過措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **786 (`415M60000040024` 予算決算及び会計に係る情報通信の技術の利用に関する対象手続等を定める省令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **787 (`415M60000080017` 文部科学省関係構造改革特別区域法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **788 (`415M60000080018` 文部科学省関係構造改革特別区域法第三十五条に規定する政令等規制事業に係る省令の特例に関する措置を定める省令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **789 (`416AC0000000045` 労働審判法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **790 (`416AC0000000117` 武力攻撃事態及び存立危機事態における捕虜等の取扱いに関する法律 → 6 dst laws)**: accept **10**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **791 (`416AC0000000121` 判事補及び検事の弁護士職務経験に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **792 (`416CO0000000182` 独立行政法人中小企業基盤整備機構法施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **793 (`417AC0000000086` 会社法 → 9 dst laws)**: accept **11**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **794 (`417CO0000000342` 郵政民営化法施行令 → 2 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **795 (`417M60001000019` 地方環境局組織規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **796 (`418CO0000000024` 総合法律支援法施行令 → 5 dst laws)**: accept **11**; strictly hold **0** (none).
- **797 (`418CO0000000186` 裁判外紛争解決手続の利用の促進に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **798 (`419AC0000000023` 特別会計に関する法律 → 13 dst laws)**: accept **41**; strictly hold **0** (none).
- **799 (`419AC1000000131` 厚生年金保険の保険給付及び保険料の納付の特例等に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`trailing_paren_restriction` 1).
- **800 (`419CO0000000251` 総合研究開発機構法を廃止する法律施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **801 (`421M60000400022` 中小企業における経営の承継の円滑化に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **802 (`423CO0000000131` 東日本大震災に対処するための特別の財政援助及び助成に関する法律の厚生労働省関係規定の施行等に関する政令 → 2 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **803 (`425CO0000000237` 大規模災害からの復興に関する法律施行令 → 6 dst laws)**: accept **17**; strictly hold **0** (none).
- **804 (`503M60004000010` 公的給付の支給等の迅速かつ確実な実施のための預貯金口座の登録等に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **249** unique IDs (`W287-03`: 14, `W287-04`: 214, `W287-06`: 21; roles: `ch2_conj_chain_explicit`: 208, `ch3_same_sent_douhou`: 16, `ch3_same_sent_douhou_conj`: 1, `ch5_ctx_def_abbrev`: 7, `ch6_pinned_official_title_conj`: 17; layers: `MainProvision`: 249).
- Strictly held in this wave: **34** unique IDs (`clause_tail_exclusion_paren` 2, `clause_tail_limiting_paren` 1, `ec18_reversion_or_transitional_source` 16, `ec21_fiscal_year_bounded` 2, `enclosing_conditional_paren` 11, `trailing_paren_restriction` 2), still `未確定` in `open287.bin` and `pending287.tsv`. No guesses, exclusions, or reclassifications.
- `pending287.tsv` / `open287.bin`: **133,499** (`pending286` 133,748 minus 249).
- `round287.bin`: **154,670** rows (`存在` 145,253 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 202 union pinned current editions (66 source + 137 destination, 1 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Eleven audit-only partitions (`design745/762/765/766/767/769/774/784/785/794/800.md`) contribute 0 rows to `round287.bin` and retain all 22 of their held IDs in `pending287.tsv` / `open287.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round287.lean` (`16,137,390` B) twice, independently, with exit code 0 (`Run 1: 3.6970s`, `Run 2: 3.5677s`).
