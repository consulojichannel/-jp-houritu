# Round 283 formal integration

[前次の未確定スナップショット](../../data/open282.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/748d8d79f3fcf59de9761633f7b0e250cf34b0f0/data/round283.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/748d8d79f3fcf59de9761633f7b0e250cf34b0f0/data/open283.bin)

Formal Lean 4.12.0 proof verified (`Round283.lean` SHA-256 `3e72609107d0c5dd8fa1992db51b441b7c84896d8556cc2705890ca039fc166e`, `round283.bin` SHA-256 `a6e9d26773cd3cc26c78240410a80889a553c29027a4c2a81fe26fdf27ea56bf`, `open283.bin` SHA-256 `6de712ff6464d5c42ade55c31329483d8ab2d5c7363a455bdf2095c7a9c69e17`, `round283heads.bin` SHA-256 `c4bbc3051fc3b1da2469fac269004b5c7a29103904908d710e76eb58138bf2b7`, independent 2-run exit code 0). Parent inputs match R282 published state (`pending282.tsv` `71fa19610b0d1fc353059ddd859fd62561c37512fcf32a7a626c2205aaed1b28`, `open282.bin` `fd5b0cce372bbb3e1c3327d97c9aaa80de8ba510213430617da83cf93cc554c6`, `round282.bin` `7a8b9f8407ce5926d65f5fe70a4284063ced55dd1ea36e65c44a64c70153cfa1`). Wave 283 integrates 163 unconditional primary-source confirmed citations across 39 adopted current pinned laws (plus 3 audit-only partitions `design613.md` `359AC0000000086`, `design616.md` `407M50000100033`, `design617.md` `410CO0000000412` with 0 confirmed / 12 strictly held, totaling 42 formal designs `design584.md`–`design625.md`): 64 isolated Act prose self-law citations and 99 reading-replacement table citations (12 `col0`, 17 `col1`, 70 `col2`; all `len(col1) >= 4`, unique verbatim host match, clean balanced-paren-stripped host/lead-in context, unbroken `BorderTop/Bottom="none"` empty-`col0` inheritance, target unit existence). Strictly held 62 citations (incl. 1 real false-positive `JP261214-646187` caught by balanced-paren external prefix check, 5 exclusion/limiting phrases, 2 nested conditional/inclusion parens, 5 blanket `各号`/range `から…まで`, 49 short `col1 <= 3` chars incl. 4 non-unique host matches) remain `未確定` in `pending283.tsv` and `open283.bin` without guessing or exclusion. Twenty-five newly required Wave 283 revision probes and extra article probes across 15 already-registered revisions were added to `egov_v2/future_wave_preflight.py` (total 105 revisions; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 283 preflight (`preflight_ready`, 42 edition pins, 42/42 `common_body_projections`, `fixture-wave283` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 168/168 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **584 (`138AC0000000054` 工場抵当法)**: accept **9**; strictly hold **0** (none).
- **585 (`141AC0000000029` 刑法施行法)**: accept **2**; strictly hold **0** (none).
- **586 (`143AC0000000054` 関税定率法)**: accept **5**; strictly hold **0** (none).
- **587 (`210AC0000000057` 公有水面埋立法)**: accept **21**; strictly hold **0** (none).
- **588 (`210AC0000000076` 軌道法)**: accept **2**; strictly hold **0** (none).
- **589 (`306AC0000000015` 抵当証券法)**: accept **5**; strictly hold **0** (none).
- **590 (`321IO0000000118` 物価統制令)**: accept **8**; strictly hold **0** (none).
- **591 (`322AC1000000136` 最高裁判所裁判官国民審査法)**: accept **4**; strictly hold **0** (none).
- **592 (`323AC0000000080` 減額社債に対する措置等に関する法律)**: accept **1**; strictly hold **0** (none).
- **593 (`323CO0000000074` 児童福祉法施行令)**: accept **4**; strictly hold **0** (none).
- **594 (`324AC0000000100` 建設業法)**: accept **8**; strictly hold **2** (`short_col1_len_3` 2).
- **595 (`324AC0000000182` 中小企業等協同組合法施行法)**: accept **1**; strictly hold **0** (none).
- **596 (`324AC0000000268` 漁業法施行法)**: accept **1**; strictly hold **0** (none).
- **597 (`324M50004000014` 建設業法施行規則)**: accept **7**; strictly hold **7** (`short_col1_len_3` 6, `short_col1_non_unique_in_host` 1).
- **598 (`325M50004000040` 建築基準法施行規則)**: accept **6**; strictly hold **6** (`short_col1_len_2` 3, `short_col1_non_unique_in_host` 3).
- **599 (`326AC0000000149` 船舶職員及び小型船舶操縦者法)**: accept **3**; strictly hold **3** (`enclosing_conditional_paren` 2, `short_col1_len_3` 1).
- **600 (`326AC0000000289` 旧外貨債処理法による借換済外貨債の証券の一部の有効化等に関する法律)**: accept **1**; strictly hold **0** (none).
- **601 (`326AC1000000250` 森林法施行法)**: accept **2**; strictly hold **0** (none).
- **602 (`326M50000800091` 船舶職員及び小型船舶操縦者法施行規則)**: accept **4**; strictly hold **0** (none).
- **603 (`327AC0000000266` 防衛省の職員の給与等に関する法律)**: accept **4**; strictly hold **0** (none).
- **604 (`328AC1000000182` 国家公務員退職手当法)**: accept **4**; strictly hold **0** (none).
- **605 (`332CO0000000043` 租税特別措置法施行令)**: accept **4**; strictly hold **0** (none).
- **606 (`332M50000002083` 試験研究の用に供する原子炉等の設置、運転等に関する規則)**: accept **5**; strictly hold **1** (`col2_range_phrase` 1).
- **607 (`332M50000002084` 核燃料物質の使用等に関する規則)**: accept **3**; strictly hold **0** (none).
- **608 (`335AC0000000036` 関税暫定措置法)**: accept **1**; strictly hold **0** (none).
- **609 (`337AC0000000069` 建物の区分所有等に関する法律)**: accept **3**; strictly hold **0** (none).
- **610 (`339CO0000000224` 母子及び父子並びに寡婦福祉法施行令)**: accept **6**; strictly hold **1** (`short_col1_with_col2_exclusion` 1).
- **611 (`340M50004000007` 河川法施行規則)**: accept **3**; strictly hold **6** (`col2_kakugo_phrase` 1, `short_col1_len_3` 5).
- **612 (`353M50000800070` 船舶に設置する原子炉（研究開発段階にあるものを除く。）の設置、運転等に関する規則)**: accept **3**; strictly hold **0** (none).
- **613 (`359AC0000000086` 電気通信事業法)**: accept **0**; strictly hold **4** (`short_col1_with_col2_limiting` 4) (audit-only partition; 0 added to ledger).
- **614 (`403AC0000000071` 日本国との平和条約に基づき日本の国籍を離脱した者等の出入国管理に関する特例法)**: accept **1**; strictly hold **0** (none).
- **615 (`405M50000800003` 国際観光ホテル整備法施行規則)**: accept **5**; strictly hold **0** (none).
- **616 (`407M50000100033` 原子爆弾被爆者に対する援護に関する法律施行規則)**: accept **0**; strictly hold **5** (`short_col1_len_2` 5) (audit-only partition; 0 added to ledger).
- **617 (`410CO0000000412` 介護保険法施行令)**: accept **0**; strictly hold **3** (`col2_range_phrase` 1, `short_col1_len_2` 2) (audit-only partition; 0 added to ledger).
- **618 (`411AC0000000081` 住宅の品質確保の促進等に関する法律)**: accept **3**; strictly hold **0** (none).
- **619 (`413M60000800092` 解体工事業に係る登録等に関する省令)**: accept **5**; strictly hold **6** (`col2_kakugo_phrase` 1, `short_col1_len_3` 5).
- **620 (`414M60000002086` 北朝鮮当局によって拉致された被害者等の支援に関する法律施行規則)**: accept **6**; strictly hold **6** (`short_col1_len_2` 6).
- **621 (`415CO0000000308` 小規模企業共済法の一部を改正する法律の施行に伴う経過措置に関する政令)**: accept **1**; strictly hold **0** (none).
- **622 (`416AC0000000114` 武力攻撃事態等における特定公共施設等の利用に関する法律)**: accept **2**; strictly hold **5** (`short_col1_len_2` 4, `short_col1_len_3` 1).
- **623 (`416AC0000000128` 金融機能の強化のための特別措置に関する法律)**: accept **3**; strictly hold **2** (`col1_host_ext_prefix_after_paren_strip` 1, `col2_range_phrase` 1).
- **624 (`416M60000100051` 独立行政法人医薬品医療機器総合機構法施行規則)**: accept **2**; strictly hold **5** (`short_col1_len_2` 3, `short_col1_len_3` 2).
- **625 (`417M60000200019` 動物用医薬品、動物用医薬部外品及び動物用再生医療等製品の品質管理の基準に関する省令)**: accept **5**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **163** unique IDs (`W283-01`: 100, `W283-03`: 6, `W283-04`: 5, `W283-05`: 2, `W283-06`: 50; roles: `col0`: 12, `col1`: 17, `col2`: 70, `prose`: 64).
- Strictly held in this wave: **62** unique IDs (`col1_host_ext_prefix_after_paren_strip` 1, `col2_kakugo_phrase` 2, `col2_range_phrase` 3, `enclosing_conditional_paren` 2, `short_col1_len_2` 23, `short_col1_len_3` 22, `short_col1_non_unique_in_host` 4, `short_col1_with_col2_exclusion` 1, `short_col1_with_col2_limiting` 4), still `未確定` in `open283.bin` and `pending283.tsv`. No guesses, exclusions, or reclassifications.
- `pending283.tsv` / `open283.bin`: **134,099** (`pending282` 134,262 minus 163).
- `round283.bin`: **154,070** rows (`存在` 144,653 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 42 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Audit-only partitions 613 (`359AC0000000086`, 0/4), 616 (`407M50000100033`, 0/5), and 617 (`410CO0000000412`, 0/3) are handled per contract with 0 rows added to ledger and all 12 held IDs preserved in `pending283.tsv` / `open283.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round283.lean` (`16,074,115` B) twice, independently, with exit code 0 (`Run 1: 2.9705s`, `Run 2: 2.8975s`).
