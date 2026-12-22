# Round 289 formal integration

[前次の未確定スナップショット](../../data/open288.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/round289.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/open289.bin)

Formal Lean 4.12.0 proof verified (`Round289.lean` SHA-256 `8e1ceb5e52735454556c34504c4d1212f82f7e67119ec66d7d2c0e5b457ebd3c`, `round289.bin` SHA-256 `50d65e5b210ab3fcb13558354734772a5abb21756f18b39cdddf668077a9dd11`, `open289.bin` SHA-256 `010c4ed8c81939ee5341f6246a2f93a3867f8734444993430ce5923cb26a8191`, `round289heads.bin` SHA-256 `2787950fd48a7cddd85e249077d539013b9af12f4abf30f82b6e09b0746714c4`, independent 2-run exit code 0). Parent inputs match R288 published state (`pending288.tsv` `329608b554aafa0a103e3f1aa21f9525781ff0cc33535e9d992183195c58c968`, `open288.bin` `803cb7221da2134d11687e1aefc6ebdae63a56fe2f3e9a740f6f9765c7b1cec1`, `round288.bin` `aff57272677fc7cc71c42343621ab690f08fbca64e43843baac1e633e74a6e41`). Wave 289 integrates 224 unconditional primary-source confirmed citations (all 224 MainProvision; completing 100% of `0500_explicit` 474 HC items + `0800_missing` S3 sub-batch) across 123 formal designs (`design916.md`–`design1038.md`, incl. 22 zero-confirmed audit-only designs `design931/933/936/954/956/967/971/976/978/981/982/983/1000/1002/1004/1006/1010/1024/1028/1031/1034/1037.md`; 101 adopting source laws -> 120 adopted destination laws within 258 union pinned current revisions): 157 `ch2_conj_chain_explicit`, 28 `ch3_same_sent_douhou`, 25 `ch6_pinned_official_title_conj`, 6 `ch5_ctx_def_abbrev`, 3 `ch4_same_sent_inline_abbrev_conj`, 2 `ch4_same_sent_inline_abbrev`, 2 `ch3_same_sent_douhou_conj`, and 1 `ch3b_same_sent_pinned_title_douhou`. Strictly held 49 citations (16 `enclosing_conditional_paren` [incl. original SupplProvision `JP261214-855667` `S:17` and table cell `JP261214-253419`], 10 `trailing_paren_restriction`, 6 `ec26_sibling_or_script_hazard`, 5 `chain_final_korera_junyo_paren`, 4 `ec21_fiscal_year_bounded_source_statute`, 3 `ec19_closed_paren_valley`, 3 `clause_tail_exclusion_paren`, 2 `clause_tail_limiting_paren`) remain `未確定` in `pending289.tsv` and `open289.bin` without guessing or exclusion. One hundred seventy-three newly required Wave 289 revision probes (incl. new `S:17` on `425AC0000000067_20251201_507AC0000000055`) and 60 extended existing revision probes (preserving all 34 prior `S:` probes) were registered in `egov_v2/future_wave_preflight.py` (total 811 revisions, 35 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 289 preflight (`preflight_ready`, 258 edition pins, 258/258 `common_body_projections` incl. 6 `S:` probes, `fixture-wave289` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 492/492 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **916 (`215M10000008036` 健康保険法施行規則 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **917 (`322IO0000000165` 予算決算及び会計令 → 2 dst laws)**: accept **3**; strictly hold **1** (`trailing_paren_restriction` 1).
- **918 (`323AC0000000025` 金融商品取引法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **919 (`323AC0000000242` 水産業協同組合法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **920 (`325AC0000000218` 港湾法 → 4 dst laws)**: accept **4**; strictly hold **0** (none).
- **921 (`325CO0000000245` 地方税法施行令 → 5 dst laws)**: accept **4**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **922 (`326CO0000000319` 出入国管理及び難民認定法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **923 (`327AC0000000292` 地方公営企業法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **924 (`329M50000040039` 国税収納金整理資金事務取扱規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **925 (`331M50000040086` 債権管理事務取扱規則 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **926 (`334M50000040010` 国家公務員宿舎法施行規則 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **927 (`335AC0000000105` 道路交通法 → 3 dst laws)**: accept **2**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **928 (`336AC0000000223` 災害対策基本法 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **929 (`336M50000400095` 割賦販売法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **930 (`337AC0000000152` 地方公務員等共済組合法 → 3 dst laws)**: accept **1**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **931 (`338M50000040059` 財務諸表等の用語、様式及び作成方法に関する規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **4** (`chain_final_korera_junyo_paren` 2, `enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **932 (`345AC0000000136` 海洋汚染等及び海上災害の防止に関する法律 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **933 (`345M50000800007` 自動車登録規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **5** (`ec26_sibling_or_script_hazard` 5).
- **934 (`347M50002000032` 労働安全衛生規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **935 (`350M50002000003` 雇用保険法施行規則 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **936 (`351M50000040028` 連結財務諸表の用語、様式及び作成方法に関する規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **4** (`chain_final_korera_junyo_paren` 2, `enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **937 (`353AC0000000036` 森林組合法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **938 (`405M50000240001` 農業協同組合及び農業協同組合連合会の信用事業に関する命令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **939 (`405M50000240002` 漁業協同組合等の信用事業等に関する命令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **940 (`405M50000400066` 計量法関係手数料規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **941 (`407M50000100007` 阪神・淡路大震災に対処するための厚生省関係の特例に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **942 (`407M50000400077` 電気事業法施行規則 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **943 (`408AC0000000095` 金融機関等の更生手続の特例等に関する法律 → 4 dst laws)**: accept **2**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **944 (`410CO0000000263` 中心市街地の活性化に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **945 (`410CO0000000338` 金融機能の再生のための緊急措置に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **946 (`411AC0000000103` 独立行政法人通則法 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **947 (`411CO0000000201` 中小企業等経営強化法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **948 (`411M50000008035` 住民基本台帳法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **949 (`411M50000400062` 大規模小売店舗立地法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **950 (`412AC0000000050` 公益的法人等への一般職の地方公務員の派遣等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **951 (`412CO0000000041` 行政機関の保有する情報の公開に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **952 (`412CO0000000278` 国税審議会令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **953 (`412RJNJ22001000` 人事院規則二二―一（倫理法又は同法に基づく命令に違反した場合の懲戒処分の基準） → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **954 (`413M60000018002` 戸籍等の謄本等又は戸籍の附票等の写しの交付の請求の受付及び引渡しの事務の郵便局における取扱いに関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **955 (`413M60000040001` 財務省組織規則 → 4 dst laws)**: accept **5**; strictly hold **0** (none).
- **956 (`413M60000102006` 確定拠出年金運営管理機関に関する命令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec19_closed_paren_valley` 1).
- **957 (`413M60000202016` 農林中央金庫法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **958 (`413M60001000023` ポリ塩化ビフェニル廃棄物の適正な処理の推進に関する特別措置法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **959 (`414AC0000000081` 文化財の不法な輸出入等の規制等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **960 (`414AC0000000147` 独立行政法人中小企業基盤整備機構法 → 4 dst laws)**: accept **4**; strictly hold **0** (none).
- **961 (`414CO0000000199` 独立行政法人等の保有する情報の公開に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **962 (`414CO0000000389` 使用済自動車の再資源化等に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **963 (`415AC0000000048` 食品安全基本法 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **964 (`415AC0000000057` 個人情報の保護に関する法律 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **965 (`415CO0000000343` 独立行政法人農業者年金基金法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **966 (`415CO0000000478` 国立大学法人法施行令 → 4 dst laws)**: accept **3**; strictly hold **2** (`chain_final_korera_junyo_paren` 1, `trailing_paren_restriction` 1).
- **967 (`415M60000002076` 南海トラフ地震に係る地震防災対策の推進に関する特別措置法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **968 (`415M60000100086` 健康増進法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **969 (`415M600017C0001` 遺伝子組換え生物等の使用等の規制による生物の多様性の確保に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **970 (`416AC0000000123` 不動産登記法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **971 (`416CO0000000369` 船員職業安定法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **972 (`416CO0000000393` 武力攻撃事態及び存立危機事態における捕虜等の取扱いに関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **973 (`416M60000008051` 地方独立行政法人法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **974 (`416M60000100171` 医薬品の製造販売後の調査及び試験の実施の基準に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **975 (`417M60000002053` 地域再生法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **976 (`417M60000002092` 日本海溝・千島海溝周辺海溝型地震に係る地震防災対策の推進に関する特別措置法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **977 (`417M60000010035` 夫婦財産契約登記規則 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **978 (`417M60000F40003` 中小企業団体の組織に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **979 (`418AC0000000004` 石綿による健康被害の救済に関する法律 → 3 dst laws)**: accept **4**; strictly hold **0** (none).
- **980 (`418M60000002067` 防衛省職員の留学費用の償還に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **981 (`418M60000010065` 戸籍等の謄本等の交付の請求の受付及び引渡しの業務の公共サービス実施民間事業者における実施に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **982 (`418M60000100175` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく地域活動支援センターの設備及び運営に関する基準 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **983 (`418M60001000003` 環境省関係石綿による健康被害の救済に関する法律施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **984 (`419CO0000000124` 特別会計に関する法律施行令 → 2 dst laws)**: accept **5**; strictly hold **0** (none).
- **985 (`419M60000002017` 消費者契約法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **986 (`419M60002000010` 地方防衛局組織規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **987 (`420M60000002084` 行政執行法人の役員の退職管理に関する内閣官房令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **988 (`420M60000008156` 特定小規模施設における必要とされる防火安全性能を有する消防の用に供する設備等に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **989 (`420M60000100002` 社会保障協定の実施に伴う国民年金法施行規則及び厚生年金保険法施行規則の特例等に関する省令 → 4 dst laws)**: accept **4**; strictly hold **0** (none).
- **990 (`420M60000180002` 社会福祉士介護福祉士学校指定規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **991 (`420M60000200010` 水産業協同組合法施行規則 → 2 dst laws)**: accept **2**; strictly hold **2** (`enclosing_conditional_paren` 1, `trailing_paren_restriction` 1).
- **992 (`420M60000800091` 国土交通省関係地域における歴史的風致の維持及び向上に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **993 (`420M60000F5A001` 犯罪による収益の移転防止に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **994 (`420M60001A80001` エコツーリズム推進法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **995 (`421AC0000000048` 消費者庁及び消費者委員会設置法 → 5 dst laws)**: accept **4**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **996 (`421AC1000000081` 水俣病被害者の救済及び水俣病問題の解決に関する特別措置法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **997 (`421CO0000000215` 消費者庁組織令 → 5 dst laws)**: accept **4**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **998 (`421M60000100165` 日本年金機構の業務運営に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **999 (`422M60000100038` 高度専門医療に関する研究等を行う国立研究開発法人の業務運営、財務及び会計並びに人事管理に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1000 (`422M60000100051` 平成二十二年度等における子ども手当の支給に関する法律施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec21_fiscal_year_bounded_source_statute` 1).
- **1001 (`423AC0000000040` 東日本大震災に対処するための特別の財政援助及び助成に関する法律 → 3 dst laws)**: accept **2**; strictly hold **2** (`clause_tail_limiting_paren` 1, `enclosing_conditional_paren` 1).
- **1002 (`423M60000102009` 厚生労働省関係東日本大震災復興特別区域法第二条第四項に規定する省令の特例に関する措置及びその適用を受ける復興推進事業を定める命令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec19_closed_paren_valley` 1).
- **1003 (`424CO0000000115` 福島復興再生特別措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1004 (`424M60000040006` 復興特別所得税に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1005 (`425AC0000000078` 国家公務員の配偶者同行休業に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1006 (`425AC0000000091` 裁判官の配偶者同行休業に関する法律 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1007 (`425AC1000000080` 国会職員の配偶者同行休業に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1008 (`425CO0000000122` 新型インフルエンザ等対策特別措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1009 (`425M60000008008` 大都市地域における特別区の設置に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1010 (`425M60000008049` 福島復興再生特別措置法第二十六条等の地方税の課税免除又は不均一課税に伴う措置が適用される場合等を定める省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec26_sibling_or_script_hazard` 1).
- **1011 (`426AC1000000085` 地域自然資産区域における自然環境の保全及び持続可能な利用の推進に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1012 (`426CO0000000013` 産業競争力強化法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1013 (`426CO0000000193` 国と民間企業との間の人事交流に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1014 (`426CO0000000213` 子ども・子育て支援法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1015 (`426RJNJ21000006` 人事院規則二一―〇（国と民間企業との間の人事交流） → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1016 (`427CO0000000256` 令和三年東京オリンピック競技大会・東京パラリンピック競技大会特別措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1017 (`427CO0000000258` 平成三十一年ラグビーワールドカップ大会特別措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1018 (`427M60000002062` 消費者の財産的被害等の集団的な回復のための民事の裁判手続の特例に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1019 (`429M60000008079` 地方独立行政法人法別表及び地方独立行政法人法施行令第五条第一項の総務省令で定める事務を定める省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1020 (`431M60000010005` 特定技能雇用契約及び一号特定技能外国人支援計画の基準等を定める省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1021 (`501CO0000000003` 令和七年に開催される国際博覧会の準備及び運営のために必要な特別措置に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1022 (`501M60001C00003` フロン類の使用の合理化及び管理の適正化に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1023 (`503M60000002035` 金融サービス仲介業者等に関する内閣府令 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1024 (`503M60000800068` 国土交通省の所管する法律の規定に基づく立入検査等の際に携帯する職員の身分を示す証明書の様式に関する省令 → 1 dst laws) [AUDIT-ONLY] [SupplProvision]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1025 (`503M60000A00006` 畜舎等の建築等及び利用の特例に関する法律施行規則 → 3 dst laws)**: accept **5**; strictly hold **0** (none).
- **1026 (`504CO0000000226` 令和九年に開催される国際園芸博覧会の準備及び運営のために必要な特別措置に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1027 (`504CO0000000394` 経済施策を一体的に講ずることによる安全保障の確保の推進に関する法律施行令 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **1028 (`505M60000008043` 地方団体に対して交付すべき令和五年度分の震災復興特別交付税の額の算定方法、決定時期及び決定額並びに交付時期及び交付額等の特例に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec21_fiscal_year_bounded_source_statute` 1).
- **1029 (`506CO0000000005` 令和六年能登半島地震による災害についての特定非常災害及びこれに対し適用すべき措置の指定に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1030 (`506M60000008011` 特定アクセス行為等実施計画及び識別符号の基準に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1031 (`507M60000008043` 地方団体に対して交付すべき令和七年度分の震災復興特別交付税の額の算定方法、決定時期及び決定額並びに交付時期及び交付額等の特例に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec21_fiscal_year_bounded_source_statute` 1).
- **1032 (`508CO0000000260` 令和八年熊本地震による災害についての特定非常災害及びこれに対し適用すべき措置の指定に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1033 (`508CO0000000261` 令和八年熊本地震による災害についての総合法律支援法第三十条第一項第四号の規定による指定等に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1034 (`508CO0000000360` 重要品種の育成及びその種苗の生産の振興に関する法律施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec19_closed_paren_valley` 1).
- **1035 (`508M60000002026` 地方公共団体情報システムの標準化に関する法律第二条第一項に規定する標準化対象事務を定める政令に規定するデジタル庁令・総務省令で定める事務を定める命令第十条に規定する事務の処理に係るシステムに必要とされる機能等に関する標準化基準を定める内閣府令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1036 (`508M60000008031` 地方公共団体情報システムの標準化に関する法律第二条第一項に規定する標準化対象事務を定める政令に規定するデジタル庁令・総務省令で定める事務を定める命令第三条各号に規定する事務の処理に係るシステムに必要とされる機能等に関する標準化基準を定める省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1037 (`508M60000008066` 地方団体に対して交付すべき令和八年度分の震災復興特別交付税の額の算定方法、決定時期及び決定額並びに交付時期及び交付額等の特例に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec21_fiscal_year_bounded_source_statute` 1).
- **1038 (`508M60004008008` 地方公共団体情報システムの標準化に関する法律第七条第一項に規定する各地方公共団体情報システムに共通する基準のうち電磁的記録において用いられる用語及び符号の相互運用性の確保その他の地方公共団体情報システムに係る互換性の確保に関する標準を定める命令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **224** unique IDs (`W289-03`: 14, `W289-04`: 178, `W289-05`: 1, `W289-06`: 31; roles: `ch2_conj_chain_explicit`: 157, `ch3_same_sent_douhou`: 28, `ch3_same_sent_douhou_conj`: 2, `ch3b_same_sent_pinned_title_douhou`: 1, `ch4_same_sent_inline_abbrev`: 2, `ch4_same_sent_inline_abbrev_conj`: 3, `ch5_ctx_def_abbrev`: 6, `ch6_pinned_official_title_conj`: 25; layers: `MainProvision`: 224).
- Strictly held in this wave: **49** unique IDs (`chain_final_korera_junyo_paren` 5, `clause_tail_exclusion_paren` 3, `clause_tail_limiting_paren` 2, `ec19_closed_paren_valley` 3, `ec21_fiscal_year_bounded_source_statute` 4, `ec26_sibling_or_script_hazard` 6, `enclosing_conditional_paren` 16, `trailing_paren_restriction` 10), still `未確定` in `open289.bin` and `pending289.tsv`. No guesses, exclusions, or reclassifications.
- `pending289.tsv` / `open289.bin`: **133,011** (`pending288` 133,235 minus 224).
- `round289.bin`: **155,158** rows (`存在` 145,741 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 258 union pinned current editions (123 source + 141 destination, 6 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Twenty-two audit-only partitions (`design931/933/936/954/956/967/971/976/978/981/982/983/1000/1002/1004/1006/1010/1024/1028/1031/1034/1037.md`) contribute 0 rows to `round289.bin` and retain all 32 of their held IDs in `pending289.tsv` / `open289.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round289.lean` (`16,186,832` B) twice, independently, with exit code 0 (`Run 1: 4.0824s`, `Run 2: 3.8183s`).
