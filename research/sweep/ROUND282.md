# Round 282 formal integration

[前次の未確定スナップショット](../../data/open281.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/round282.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/open282.bin)

Formal Lean 4.12.0 proof verified (`Round282.lean` SHA-256 `cf5b59604cf8e4dfdfce39aed600c67f56dd2a662a13a8d6b875874271755fdb`, `round282.bin` SHA-256 `7a8b9f8407ce5926d65f5fe70a4284063ced55dd1ea36e65c44a64c70153cfa1`, `open282.bin` SHA-256 `fd5b0cce372bbb3e1c3327d97c9aaa80de8ba510213430617da83cf93cc554c6`, `round282heads.bin` SHA-256 `a71fa20a31ac8799a542e2d17382cbb67e938ffbcfd53b107d869c6b9f3a51dc`, independent 2-run exit code 0). Parent inputs match R281 published state (`pending281.tsv` `2537a752b5e283483d1723f599f2a3a127b35f1f03ffd24a7016197174039afa`, `open281.bin` `49187bcee5c5f07fdc42319e620a2ce845c8a70df735b07643e65f7deebfe672`, `round281.bin` `8bc0c8a5c336a58aa98d57cba6c37908b58f7cf1efffe9d77f3cc20963a0fbeb`). Wave 282 integrates 200 unconditional primary-source confirmed citations across 28 adopted current pinned laws (plus 1 audit-only partition `design562.md` `325M50004000040` with 0 confirmed / 1 strictly held, totaling 29 formal designs `design555.md`–`design583.md`): 157 isolated Act prose self-law citations and 43 empty-`col0` unbroken `BorderTop/Bottom="none"` inherited reading-replacement table `col1`/`col2` citations (27 `col1`, 16 `col2`; all `len(col1) >= 4`, unique verbatim host match, clean host/lead-in context, target unit existence). Strictly held 9 citations (3 short 3-char `col1`, 3 exclusion/exception, 2 blanket `各号`, 1 enclosing conditional parenthesis) remain `未確定` in `pending282.tsv` and `open282.bin` without guessing or exclusion. Eighteen newly required Wave 282 revision probes and extra article probes across 11 already-registered revisions were added to `egov_v2/future_wave_preflight.py` (full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 282 preflight (`preflight_ready`, 29 edition pins, 29/29 `common_body_projections`, `fixture-wave282` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 116/116 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **555 (`322AC0000000054` 昭和二十二年法律第五十四号（私的独占の禁止及び公正取引の確保に関する法律）)**: accept **13**; strictly hold **2** (`col2_disjunct_with_proviso_exclusion` 2).
- **556 (`323AC0000000025` 金融商品取引法)**: accept **3**; strictly hold **0** (none).
- **557 (`323AC1000000186` 消防法)**: accept **2**; strictly hold **0** (none).
- **558 (`323CO0000000074` 児童福祉法施行令)**: accept **1**; strictly hold **0** (none).
- **559 (`323M40000100011` 児童福祉法施行規則)**: accept **1**; strictly hold **0** (none).
- **560 (`325AC1000000100` 公職選挙法)**: accept **1**; strictly hold **0** (none).
- **561 (`325CO0000000245` 地方税法施行令)**: accept **2**; strictly hold **0** (none).
- **562 (`325M50004000040` 建築基準法施行規則)**: accept **0**; strictly hold **1** (`short_col1_3char_generic_in_drift_table` 1) (audit-only partition; 0 added to ledger).
- **563 (`327AC0000000140` 日本国とアメリカ合衆国との間の相互協力及び安全保障条約第六条に基づく施設及び区域並びに日本国における合衆国軍隊の地位に関する協定の実施に伴う土地等の使用等に関する特別措置法)**: accept **1**; strictly hold **0** (none).
- **564 (`328AC1000000182` 国家公務員退職手当法)**: accept **5**; strictly hold **0** (none).
- **565 (`332AC0000000026` 租税特別措置法)**: accept **5**; strictly hold **0** (none).
- **566 (`332AC0000000177` 水道法)**: accept **1**; strictly hold **0** (none).
- **567 (`332CO0000000043` 租税特別措置法施行令)**: accept **2**; strictly hold **0** (none).
- **568 (`337AC0000000069` 建物の区分所有等に関する法律)**: accept **1**; strictly hold **0** (none).
- **569 (`339CO0000000224` 母子及び父子並びに寡婦福祉法施行令)**: accept **6**; strictly hold **2** (`short_col1_3char_bare_art_empty_col0` 2).
- **570 (`340AC0000000034` 法人税法)**: accept **1**; strictly hold **0** (none).
- **571 (`340M50000040012` 法人税法施行規則)**: accept **1**; strictly hold **0** (none).
- **572 (`342AC0000000104` 昭和四十二年度以後における国家公務員等共済組合等からの年金の額の改定に関する法律)**: accept **71**; strictly hold **0** (none).
- **573 (`342AC0000000105` 昭和四十二年度以後における地方公務員等共済組合法の年金の額の改定等に関する法律)**: accept **11**; strictly hold **0** (none).
- **574 (`344AC0000000046` 租税条約等の実施に伴う所得税法、法人税法及び地方税法の特例等に関する法律)**: accept **2**; strictly hold **0** (none).
- **575 (`344AC0000000094` 昭和四十四年度以後における私立学校教職員共済組合からの年金の額の改定に関する法律)**: accept **40**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **576 (`359AC0000000086` 電気通信事業法)**: accept **1**; strictly hold **0** (none).
- **577 (`401AC0000000083` 貨物自動車運送事業法)**: accept **10**; strictly hold **0** (none).
- **578 (`413M60000800092` 解体工事業に係る登録等に関する省令)**: accept **2**; strictly hold **0** (none).
- **579 (`416AC0000000128` 金融機能の強化のための特別措置に関する法律)**: accept **1**; strictly hold **0** (none).
- **580 (`416M60000100051` 独立行政法人医薬品医療機器総合機構法施行規則)**: accept **1**; strictly hold **2** (`col2_kakugo_phrase_empty_col0` 2).
- **581 (`416M60000200107` 動物用医薬品等取締規則)**: accept **6**; strictly hold **1** (`host_leadin_prev_para_exclusion_on_host` 1).
- **582 (`419AC1000000051` 日本国憲法の改正手続に関する法律)**: accept **1**; strictly hold **0** (none).
- **583 (`426AC0000000068` 行政不服審査法)**: accept **8**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **200** unique IDs (`W282-01`: 43, `W282-03`: 13, `W282-04`: 6, `W282-05`: 2, `W282-06`: 136; roles: `col1`: 27, `col2`: 16, `prose`: 157).
- Strictly held in this wave: **9** unique IDs (`col2_disjunct_with_proviso_exclusion` 2, `col2_kakugo_phrase_empty_col0` 2, `enclosing_conditional_paren` 1, `host_leadin_prev_para_exclusion_on_host` 1, `short_col1_3char_bare_art_empty_col0` 2, `short_col1_3char_generic_in_drift_table` 1), still `未確定` in `open282.bin` and `pending282.tsv`. No guesses, exclusions, or reclassifications.
- `pending282.tsv` / `open282.bin`: **134,262** (`pending281` 134,462 minus 200).
- `round282.bin`: **153,907** rows (`存在` 144,490 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 29 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Partition 562 (`325M50004000040`, `design562.md`) is handled per contract as an audit-only partition (0 confirmed, 1 strictly held `JP261214-107938`). The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round282.lean` (`16,051,849` B) twice, independently, with exit code 0 (`Run 1: 2.9524s`, `Run 2: 3.0971s`).
