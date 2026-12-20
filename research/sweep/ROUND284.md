# Round 284 formal integration

[前次の未確定スナップショット](../../data/open283.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/round284.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/e17f83acbc8d8c60ef43cfdb2e17745a5a874f73/data/open284.bin)

Formal Lean 4.12.0 proof verified (`Round284.lean` SHA-256 `cc8feaf1ba7c0300767a9bad6852e1867cd97cef9bcd57c95a54e877bda86fc7`, `round284.bin` SHA-256 `cbc0a58b72d649032af7e0cb31a71e3e9fcffe3128b943a4389305942366e13b`, `open284.bin` SHA-256 `bd5ebf640c455a14e3e50e88bab9784ad9c30c6842652280e3c348be3eab3233`, `round284heads.bin` SHA-256 `11c8fd8e6d6205fb6c331e5bb7525d51f3d02178dc85712729e10711f6a694b8`, independent 2-run exit code 0). Parent inputs match R283 published state (`pending283.tsv` `f20220d2f81384cff2a90013eb76a614e189a72bfca82d835934196b3efe5914`, `open283.bin` `6de712ff6464d5c42ade55c31329483d8ab2d5c7363a455bdf2095c7a9c69e17`, `round283.bin` `a6e9d26773cd3cc26c78240410a80889a553c29027a4c2a81fe26fdf27ea56bf`). Wave 284 integrates 63 unconditional primary-source confirmed citations across 42 adopted current pinned laws (MainProvision 55 + original SupplProvision 8, plus 3 audit-only partitions `design649.md` `342AC0000000081`, `design650.md` `347M50002000040`, `design659.md` `419AC1000000051` with 0 confirmed / 4 strictly held, totaling 45 formal designs `design626.md`–`design670.md`): 44 isolated Act prose self-law citations, 11 reading-replacement table citations (3 `col0`, 8 `col2`; all `len(col1) >= 4`, unique verbatim host match, clean balanced-paren-stripped host/lead-in context, unbroken `BorderTop/Bottom="none"` empty-`col0` inheritance, target unit existence), and 8 unique original-`SupplProvision` definition-scope citations (`orig=1, amend=0`, verbatim defined-term match in target). Strictly held 5 citations (2 short `col1='同項'` in P649, 2 blanket `各号` in `col2` in P650/P661, 1 trailing application-inclusion parenthesis in `col2` in P659) remain `未確定` in `pending284.tsv` and `open284.bin` without guessing or exclusion. Forty-three newly required Wave 284 revision probes, 1 extended existing revision probe, and 8 `S:<art>` original-`SupplProvision` probes (with strict `orig==1 and amend==0` projection support) were added to `egov_v2/future_wave_preflight.py` (total 148 revisions; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 284 preflight (`preflight_ready`, 45 edition pins, 45/45 `common_body_projections` incl. 8/8 `S:` original SupplProvision, `fixture-wave284` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 180/180 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **626 (`132AC0000000015` 供託法)**: accept **1**; strictly hold **0** (none).
- **627 (`132AC0000000093` 行旅病人及行旅死亡人取扱法)**: accept **1**; strictly hold **0** (none).
- **628 (`138AC1000000066` 明治三十八年法律第六十六号（外国ニ於テ流通スル貨幣紙幣銀行券証券偽造変造及模造ニ関スル法律）)**: accept **1**; strictly hold **0** (none).
- **629 (`142AC0000000022` 明治四十二年法律第二十二号（立木ニ関スル法律）)**: accept **1**; strictly hold **0** (none).
- **630 (`202AC1000000016` 運河法)**: accept **1**; strictly hold **0** (none).
- **631 (`214AC0000000042` 外国人土地法)**: accept **1**; strictly hold **0** (none).
- **632 (`313AC0000000071` 陸上交通事業調整法)**: accept **3**; strictly hold **0** (none).
- **633 (`321AC0000000006` 金融機関経理応急措置法)**: accept **1**; strictly hold **0** (none).
- **634 (`321AC0000000007` 会社経理応急措置法)**: accept **2**; strictly hold **0** (none).
- **635 (`322AC0000000217` あん摩マツサージ指圧師、はり師、きゆう師等に関する法律)**: accept **1**; strictly hold **0** (none).
- **636 (`323AC0000000138` 旅館業法)**: accept **1**; strictly hold **0** (none).
- **637 (`323AC0000000204` 歯科衛生士法)**: accept **1**; strictly hold **0** (none).
- **638 (`324AC0000000257` 旧軍関係債権の処理に関する法律)**: accept **1**; strictly hold **0** (none).
- **639 (`325AC0000000127` 肥料の品質の確保等に関する法律)**: accept **2**; strictly hold **0** (none).
- **640 (`325AC0000000303` 毒物及び劇物取締法)**: accept **6**; strictly hold **0** (none).
- **641 (`325AC0100000220` 旧軍港市転換法)**: accept **1**; strictly hold **0** (none).
- **642 (`326AC0000000097` 公共土木施設災害復旧事業費国庫負担法)**: accept **3**; strictly hold **0** (none).
- **643 (`327AC0000000107` 日本国とアメリカ合衆国との間の相互協力及び安全保障条約第六条に基づく施設及び区域並びに日本国における合衆国軍隊の地位に関する協定等の実施に伴う電気通信事業法等の特例に関する法律)**: accept **1**; strictly hold **0** (none).
- **644 (`327AC1000000151` 内航海運業法)**: accept **1**; strictly hold **0** (none).
- **645 (`328AC0000000156` 元南西諸島官公署職員等の身分、恩給等の特別措置に関する法律)**: accept **1**; strictly hold **0** (none).
- **646 (`332AC0000000172` 国際海上物品運送法)**: accept **1**; strictly hold **0** (none).
- **647 (`334AC0000000155` 小売商業調整特別措置法)**: accept **1**; strictly hold **0** (none).
- **648 (`341AC0000000119` 小型船造船業法)**: accept **1**; strictly hold **0** (none).
- **649 (`342AC0000000081` 住民基本台帳法)**: accept **0**; strictly hold **2** (`short_col1_len_2` 2) (audit-only partition; 0 added to ledger).
- **650 (`347M50002000040` 高気圧作業安全衛生規則)**: accept **0**; strictly hold **1** (`col2_kakugo_phrase` 1) (audit-only partition; 0 added to ledger).
- **651 (`353AC1000000042` 成田国際空港の安全確保に関する緊急措置法)**: accept **1**; strictly hold **0** (none).
- **652 (`359AC0000000085` 日本電信電話株式会社等に関する法律)**: accept **2**; strictly hold **0** (none).
- **653 (`408AC0000000076` 排他的経済水域における漁業等に関する主権的権利の行使等に関する法律)**: accept **2**; strictly hold **0** (none).
- **654 (`411CO0000000279` 民間資金等の活用による公共施設等の整備等の促進に関する法律施行令) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **655 (`413AC0000000112` 個別労働関係紛争の解決の促進に関する法律)**: accept **6**; strictly hold **0** (none).
- **656 (`415RJNJ24000000` 人事院規則二四―〇（検察官その他の職員の法科大学院への派遣）) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **657 (`417M60000200020` 動物用医薬品、動物用医薬部外品、動物用医療機器及び動物用再生医療等製品の製造販売後安全管理の基準に関する省令)**: accept **2**; strictly hold **0** (none).
- **658 (`418M60000800092` 登録水先人養成施設及び登録水先免許更新講習に関する省令)**: accept **1**; strictly hold **0** (none).
- **659 (`419AC1000000051` 日本国憲法の改正手続に関する法律)**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1) (audit-only partition; 0 added to ledger).
- **660 (`420M60000008008` 地方公共団体の財政の健全化に関する法律施行規則) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **661 (`421M60000002048` 消費者安全法施行規則)**: accept **2**; strictly hold **1** (`col2_kakugo_phrase` 1).
- **662 (`423CO0000000399` 特定Ｂ型肝炎ウイルス感染者給付金等の支給に関する特別措置法施行令) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **663 (`424AC0000000068` 社会保障の安定財源の確保等を図る税制の抜本的な改革を行うための消費税法の一部を改正する等の法律) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **664 (`425AC0000000061` 大規模な災害の被災地における借地借家に関する特別措置法)**: accept **1**; strictly hold **0** (none).
- **665 (`428M60000008005` 行政不服審査法施行規則)**: accept **1**; strictly hold **0** (none).
- **666 (`428M60000400022` 一般送配電事業託送供給等約款料金算定規則)**: accept **2**; strictly hold **0** (none).
- **667 (`430AC0000000037` 地域における大学の振興及び若者の雇用機会の創出による若者の修学及び就業の促進に関する法律) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **668 (`502M60000100125` 新型コロナウイルス感染症等の影響に対応するための雇用保険法の臨時特例等に関する法律施行規則) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **669 (`503M62000000001` カジノ管理委員会関係特定複合観光施設区域整備法施行規則)**: accept **1**; strictly hold **0** (none).
- **670 (`505M60000008064` 総務省関係経済施策を一体的に講ずることによる安全保障の確保の推進に関する法律に基づく特定社会基盤事業者等に関する省令) [SupplProvision]**: accept **1**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **63** unique IDs (`W284-01`: 12, `W284-03`: 5, `W284-04`: 3, `W284-05`: 8, `W284-06`: 35; roles: `col0`: 3, `col2`: 8, `prose`: 52; layers: `MainProvision`: 55, `SupplProvision`: 8).
- Strictly held in this wave: **5** unique IDs (`col2_kakugo_phrase` 2, `short_col1_len_2` 2, `trailing_paren_restriction` 1), still `未確定` in `open284.bin` and `pending284.tsv`. No guesses, exclusions, or reclassifications.
- `pending284.tsv` / `open284.bin`: **134,036** (`pending283` 134,099 minus 63).
- `round284.bin`: **154,133** rows (`存在` 144,716 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 45 pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Audit-only partitions 649 (`342AC0000000081`, 0/2), 650 (`347M50002000040`, 0/1), and 659 (`419AC1000000051`, 0/1) are handled per contract with 0 rows added to ledger and all 4 held IDs (plus 1 in 661) preserved in `pending284.tsv` / `open284.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round284.lean` (`16,082,635` B) twice, independently, with exit code 0 (`Run 1: 2.9930s`, `Run 2: 2.9276s`).
