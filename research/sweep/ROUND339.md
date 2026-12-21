# Round 339 formal integration

[前次の未確定スナップショット](../../data/open338.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/bf15964d1cec27ecde623371f7297cc6550b5120/data/round339.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/bf15964d1cec27ecde623371f7297cc6550b5120/data/open339.bin)

Formal Lean 4.12.0 proof verified (`Round339.lean` SHA-256 `a50c9b21b3a11d6997a07a6a54467b10002eefa75de0e69689cc67f7c055b280`, `round339.bin` SHA-256 `200ebfaec68dfdfe4c498a8006573a18b1981eab6faeda1858ceefe35ea7b0be`, `open339.bin` SHA-256 `cbcbbe680a8e65f5ee58cf2b7a71e2d25426b7a4ac2ee8f2d7ae641b3d752708`, `round339heads.bin` SHA-256 `aeb6b15548473bdc9c5cfb5f8744ef1c2389020e4fc4e8704c08a707ee2edf1e`, independent 2-run exit code 0). Parent inputs match R338 published state (`pending338.tsv` `19b31b115270af8bed110eaec38ba4a2615e090c39f60246886ccba8756e14bb`, `open338.bin` `cb7c293c715d86c27cd4964c0b9f5b986b48e2e71f1b46f0ab2238bcbe6c25a5`, `round338.bin` `2d2f95aa4acf56ac217fe39de79f6b646f1a3054df1f70bdd40cc2ad4a42faea`). Round 339 integrates the third wave **`V2M03`** of the 7-wave Schema v2 master plan (`schema_v2_6598_master_plan.json`; wave groups W1_0135 377, W2_0215 428, W3_0315 134): **939** unconditional primary-source confirmed citations whose destination is a range / list / parenthesised multi-node expression, expanded to **4,507 target nodes** (15 rows skip 15 deleted nodes -- 12 article-level on 4 coordinates and 3 item-level on 2 coordinates -- never interpolated; 298 modifiers), from 110 source laws to 174 destination laws on 204 catalogue current revisions (472 same-law + 467 cross-law; MainProvision 939, original SupplProvision 0), reducing remaining unconfirmed to **108,127 -- below 109,000** and lifting the cumulative round ledger to **180,042 rows -- above 180,000 for the first time**. Structure classes (11): 320 `S1_article_range`, 134 `S4_kakugo`, 126 `S6_subunit_list`, 70 `S7_node_exclusion_paren`, 70 `S8_node_limitation_paren`, 67 `S2_para_range`, 56 `S9_node_inclusion_paren`, 53 `S13_range_with_modifier`, 40 `S3_item_range`, 2 `S10_node_mixed_paren`, 1 `S5_kakukou`. Each row is published as an ordinary `存在` row on its anchor article plus `schema_version = 2` and the compact `v2` payload; every row of `round338.bin` (177,225 Schema v1 + 939 V2M01 + 939 V2M02 Schema v2) is byte-unchanged (re-serialising `round339.bin` without the 939 V2M03 rows reproduces `round338.bin` byte-for-byte). `round339heads.bin` registers the paragraph / item structure of every target-node article, and `Round339.lean` proves all V2M01 + V2M02 + V2M03 node coordinates (`vnode`) next to the v1 groups, that all skipped deleted articles are absent, and that no deleted item coordinate is a required node. Both tracks of the unchanged Schema v2 stage (`v2_engine/`, engine_sig `ae5837d60f7e2a99`; Track P `sources.sqlite` + regex, Track I `laws.zip` + no-`re` code-point tokenizer; owner modes 17, eval modes `full_auto_ec1_182` 661, `proved_owner_ec119_182` 278) re-derive the destination law, anchor and every node from the pinned XML under the unified EC#1..EC#182 guard suite; strictly held: **0** -- exactly as the V2M03 prep predicted (939/0, zero divergence). Resolution logs are byte-identical to each other and to the sealed prep replica (`b50f7c1604247a0d…`), all 440 run outputs are byte-identical, and the R339 code reproduces the sealed R338 V2M02 (939/0), R337 V2M01 (939/0), R336 H01–H05 (532/0), R335 (1,084/0), R334 (1,085/0), R333 (1,085/0), R332 (1,085/0), R331 (1,376/11), R330 (1,103/8), R329 (1,094/5), R328 (1,071/25), R327 (1,033/20), R326 (1,111/6), R325 (1,083/17), R324 (1,065/11), R323 (1,000/12), W322 (214/3), W321 (275/7), W320 (204/1), W319 (312/1), W318 (155/0), W317 (157/0) and W316 (146/69) bundles byte-for-byte. No destination title is catalogue-shared (`DUP_EXPECTED = {}`). The Japanese hold-reason map is the R338 302-code map byte-for-byte (0 new codes, KeyError 0). `egov_v2/future_wave_preflight.py` keeps its 3,144 registered revisions, 57 `S:` probes, the `OS:9` probe, the `H:/P:/D:` projection and the V2M01 / V2M02 probes byte-unchanged, registers 5 new revisions (+11 article probes) and extends 147 existing revisions (+1,262 probes), 3,149 revisions in total, and verifies the SHA-256 signed `v2m03_preflight_meta.json` (manifest binding + detached signature + payload hash) with 4 non-tautological in-preflight tamper tests that call the real resolver (all rejected). Live Wave 339 preflight `preflight_ready` (204 current pins, 1,963 v2 probes verified, 16/16 invalid inputs rejected). Formal designs: `design6023.md`..`design6132.md` (110).

## Decisions

- **6023 (`131AC0000000014` 外国法人の登記及び夫婦財産契約の登記に関する法律 → 1 dst)**: accept **1** (12 target nodes); strictly hold **0** (none).
- **6024 (`212M10000800004` 軌道運輸規程 → 2 dst)**: accept **8** (28 target nodes); strictly hold **0** (none).
- **6025 (`212M10000808000` 軌道法施行規則 → 1 dst)**: accept **7** (28 target nodes); strictly hold **0** (none).
- **6026 (`215IO0000000243` 健康保険法施行令 → 2 dst)**: accept **7** (31 target nodes); strictly hold **0** (none).
- **6027 (`308AC0000000021` 農村負債整理組合法 → 1 dst)**: accept **7** (47 target nodes); strictly hold **0** (none).
- **6028 (`322AC0000000026` 学校教育法 → 2 dst)**: accept **7** (22 target nodes); strictly hold **0** (none).
- **6029 (`323AC0000000103` 公認会計士法 → 3 dst)**: accept **10** (14 target nodes); strictly hold **0** (none).
- **6030 (`323AC0000000131` 刑事訴訟法 → 2 dst)**: accept **9** (24 target nodes); strictly hold **0** (none).
- **6031 (`323AC0000000257` 行政執行法人の労働関係に関する法律 → 2 dst)**: accept **7** (29 target nodes); strictly hold **0** (none).
- **6032 (`323M40000100011` 児童福祉法施行規則 → 1 dst)**: accept **8** (38 target nodes); strictly hold **0** (none).
- **6033 (`324AC0000000183` 協同組合による金融事業に関する法律 → 3 dst)**: accept **8** (13 target nodes); strictly hold **0** (none).
- **6034 (`324CO0000000310` 連合国財産である株式の回復に関する政令 → 2 dst)**: accept **7** (14 target nodes); strictly hold **0** (none).
- **6035 (`324M50000800049` 海上運送法施行規則 → 1 dst)**: accept **7** (33 target nodes); strictly hold **0** (none).
- **6036 (`324M50004000014` 建設業法施行規則 → 2 dst)**: accept **9** (70 target nodes); strictly hold **0** (none).
- **6037 (`325AC0000000131` 電波法 → 3 dst)**: accept **9** (30 target nodes); strictly hold **0** (none).
- **6038 (`325AC0000000179` 国会議員の選挙等の執行経費の基準に関する法律 → 1 dst)**: accept **7** (20 target nodes); strictly hold **0** (none).
- **6039 (`325AC1000000228` 土地家屋調査士法 → 2 dst)**: accept **8** (9 target nodes); strictly hold **0** (none).
- **6040 (`325M50004000040` 建築基準法施行規則 → 1 dst)**: accept **10** (19 target nodes); strictly hold **0** (none).
- **6041 (`326AC0000000126` 宗教法人法 → 2 dst)**: accept **8** (48 target nodes); strictly hold **0** (none).
- **6042 (`326M50000400002` 鉱業法施行規則 → 1 dst)**: accept **7** (56 target nodes); strictly hold **0** (none).
- **6043 (`326M50010000035` 家畜伝染病予防法施行規則 → 3 dst)**: accept **9** (38 target nodes); strictly hold **0** (none).
- **6044 (`327AC0000000187` 長期信用銀行法 → 2 dst)**: accept **8** (20 target nodes); strictly hold **0** (none).
- **6045 (`327CO0000000479` 道路法施行令 → 1 dst)**: accept **7** (61 target nodes); strictly hold **0** (none).
- **6046 (`327M50000800056` 航空法施行規則 → 1 dst)**: accept **9** (94 target nodes); strictly hold **0** (none).
- **6047 (`328CO0000000240` 船員保険法施行令 → 1 dst)**: accept **7** (29 target nodes); strictly hold **0** (none).
- **6048 (`329AC1000000154` 輸出水産業の振興に関する法律 → 1 dst)**: accept **7** (64 target nodes); strictly hold **0** (none).
- **6049 (`329CO0000000110` 厚生年金保険法施行令 → 2 dst)**: accept **7** (18 target nodes); strictly hold **0** (none).
- **6050 (`329CO0000000150` 関税法施行令 → 2 dst)**: accept **9** (45 target nodes); strictly hold **0** (none).
- **6051 (`329CO0000000179` 自衛隊法施行令 → 3 dst)**: accept **8** (27 target nodes); strictly hold **0** (none).
- **6052 (`329M50000002023` 地方税法施行規則 → 3 dst)**: accept **9** (120 target nodes); strictly hold **0** (none).
- **6053 (`330M50002000022` 労働者災害補償保険法施行規則 → 2 dst)**: accept **9** (21 target nodes); strictly hold **0** (none).
- **6054 (`331AC0000000007` 道路整備特別措置法 → 1 dst)**: accept **7** (27 target nodes); strictly hold **0** (none).
- **6055 (`333AC0000000128` 国家公務員共済組合法 → 2 dst)**: accept **8** (37 target nodes); strictly hold **0** (none).
- **6056 (`333M50000040054` 国家公務員共済組合法施行規則 → 3 dst)**: accept **10** (105 target nodes); strictly hold **0** (none).
- **6057 (`334AC0000000125` 意匠法 → 1 dst)**: accept **10** (84 target nodes); strictly hold **0** (none).
- **6058 (`335CO0000000040` 実用新案登録令 → 1 dst)**: accept **8** (58 target nodes); strictly hold **0** (none).
- **6059 (`335CO0000000041` 意匠登録令 → 1 dst)**: accept **9** (61 target nodes); strictly hold **0** (none).
- **6060 (`335CO0000000259` 放射性同位元素等の規制に関する法律施行令 → 1 dst)**: accept **8** (34 target nodes); strictly hold **0** (none).
- **6061 (`335CO0000000270` 道路交通法施行令 → 2 dst)**: accept **9** (33 target nodes); strictly hold **0** (none).
- **6062 (`335M50000400013` 商標法施行規則 → 2 dst)**: accept **10** (46 target nodes); strictly hold **0** (none).
- **6063 (`335M50000400034` 実用新案登録令施行規則 → 1 dst)**: accept **9** (43 target nodes); strictly hold **0** (none).
- **6064 (`335M50000400035` 意匠登録令施行規則 → 1 dst)**: accept **10** (42 target nodes); strictly hold **0** (none).
- **6065 (`335M50000400036` 商標登録令施行規則 → 1 dst)**: accept **10** (39 target nodes); strictly hold **0** (none).
- **6066 (`336CO0000000011` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行令 → 2 dst)**: accept **7** (15 target nodes); strictly hold **0** (none).
- **6067 (`336M50000400095` 割賦販売法施行規則 → 2 dst)**: accept **9** (39 target nodes); strictly hold **0** (none).
- **6068 (`337AC0000000152` 地方公務員等共済組合法 → 2 dst)**: accept **7** (34 target nodes); strictly hold **0** (none).
- **6069 (`339M50000010046` 各種法人等登記規則 → 1 dst)**: accept **9** (33 target nodes); strictly hold **0** (none).
- **6070 (`340AC0000000033` 所得税法 → 2 dst)**: accept **9** (28 target nodes); strictly hold **0** (none).
- **6071 (`340AC0000000034` 法人税法 → 3 dst)**: accept **10** (36 target nodes); strictly hold **0** (none).
- **6072 (`341M50000400053` 一般高圧ガス保安規則 → 2 dst)**: accept **8** (71 target nodes); strictly hold **0** (none).
- **6073 (`344AC0000000046` 租税条約等の実施に伴う所得税法、法人税法及び地方税法の特例等に関する法律 → 2 dst)**: accept **10** (82 target nodes); strictly hold **0** (none).
- **6074 (`345CO0000000320` 道路構造令 → 1 dst)**: accept **9** (91 target nodes); strictly hold **0** (none).
- **6075 (`346AC0000000034` 預金保険法 → 2 dst)**: accept **11** (30 target nodes); strictly hold **0** (none).
- **6076 (`346M50000800038` 海洋汚染等及び海上災害の防止に関する法律施行規則 → 2 dst)**: accept **7** (24 target nodes); strictly hold **0** (none).
- **6077 (`349M50002000030` 労働者災害補償保険特別支給金支給規則 → 1 dst)**: accept **8** (31 target nodes); strictly hold **0** (none).
- **6078 (`350AC0000000067` 大都市地域における住宅及び住宅地の供給の促進に関する特別措置法 → 2 dst)**: accept **11** (84 target nodes); strictly hold **0** (none).
- **6079 (`351AC0000000057` 特定商取引に関する法律 → 1 dst)**: accept **10** (34 target nodes); strictly hold **0** (none).
- **6080 (`351M50000040028` 連結財務諸表の用語、様式及び作成方法に関する規則 → 1 dst)**: accept **7** (25 target nodes); strictly hold **0** (none).
- **6081 (`351M50000400004` 特定設備検査規則 → 1 dst)**: accept **7** (167 target nodes); strictly hold **0** (none).
- **6082 (`354AC0000000049` エネルギーの使用の合理化及び非化石エネルギーへの転換等に関する法律 → 1 dst)**: accept **8** (16 target nodes); strictly hold **0** (none).
- **6083 (`354CO0000000267` エネルギーの使用の合理化及び非化石エネルギーへの転換等に関する法律施行令 → 1 dst)**: accept **7** (26 target nodes); strictly hold **0** (none).
- **6084 (`359AC0000000086` 電気通信事業法 → 1 dst)**: accept **7** (20 target nodes); strictly hold **0** (none).
- **6085 (`359CO0000000319` 風俗営業等の規制及び業務の適正化等に関する法律施行令 → 4 dst)**: accept **9** (39 target nodes); strictly hold **0** (none).
- **6086 (`360AC0000000088` 労働者派遣事業の適正な運営の確保及び派遣労働者の保護等に関する法律 → 8 dst)**: accept **9** (23 target nodes); strictly hold **0** (none).
- **6087 (`360M50400000001` 風俗営業等の規制及び業務の適正化等に関する法律施行規則 → 5 dst)**: accept **7** (14 target nodes); strictly hold **0** (none).
- **6088 (`361AC0000000066` 外国弁護士による法律事務の取扱い等に関する法律 → 2 dst)**: accept **7** (22 target nodes); strictly hold **0** (none).
- **6089 (`401AC0000000083` 貨物自動車運送事業法 → 1 dst)**: accept **9** (22 target nodes); strictly hold **0** (none).
- **6090 (`401AC0000000091` 民事保全法 → 1 dst)**: accept **8** (37 target nodes); strictly hold **0** (none).
- **6091 (`402M50000400041` 工業所有権に関する手続等の特例に関する法律施行規則 → 2 dst)**: accept **11** (149 target nodes); strictly hold **0** (none).
- **6092 (`403AC0000000059` 食品等の持続的な供給を実現するための食品等事業者による事業活動の促進及び食品等の取引の適正化に関する法律 → 1 dst)**: accept **10** (42 target nodes); strictly hold **0** (none).
- **6093 (`405M50000240002` 漁業協同組合等の信用事業等に関する命令 → 2 dst)**: accept **10** (50 target nodes); strictly hold **0** (none).
- **6094 (`406CO0000000413` 不動産特定共同事業法施行令 → 2 dst)**: accept **9** (10 target nodes); strictly hold **0** (none).
- **6095 (`407CO0000000029` 阪神・淡路大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行令 → 4 dst)**: accept **9** (77 target nodes); strictly hold **0** (none).
- **6096 (`407M50000100007` 阪神・淡路大震災に対処するための厚生省関係の特例に関する省令 → 1 dst)**: accept **8** (24 target nodes); strictly hold **0** (none).
- **6097 (`409M50000200075` 動物用医薬品の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **8** (72 target nodes); strictly hold **0** (none).
- **6098 (`409M50000400011` 液化石油ガスの保安の確保及び取引の適正化に関する法律施行規則 → 1 dst)**: accept **9** (30 target nodes); strictly hold **0** (none).
- **6099 (`409M50000400023` 高圧ガス保安法に基づく指定試験機関等に関する省令 → 1 dst)**: accept **9** (88 target nodes); strictly hold **0** (none).
- **6100 (`410AC0000000092` 中心市街地の活性化に関する法律 → 3 dst)**: accept **11** (47 target nodes); strictly hold **0** (none).
- **6101 (`410CO0000000412` 介護保険法施行令 → 3 dst)**: accept **10** (24 target nodes); strictly hold **0** (none).
- **6102 (`410M50000040029` 外国為替の取引等の報告に関する省令 → 1 dst)**: accept **10** (25 target nodes); strictly hold **0** (none).
- **6103 (`411AC0000000225` 民事再生法 → 2 dst)**: accept **9** (25 target nodes); strictly hold **0** (none).
- **6104 (`412CO0000000480` 投資信託及び投資法人に関する法律施行令 → 3 dst)**: accept **10** (27 target nodes); strictly hold **0** (none).
- **6105 (`412M50000002128` 資産の流動化に関する法律施行規則 → 1 dst)**: accept **8** (30 target nodes); strictly hold **0** (none).
- **6106 (`413AC0000000075` 社債、株式等の振替に関する法律 → 4 dst)**: accept **9** (25 target nodes); strictly hold **0** (none).
- **6107 (`413M60000202016` 農林中央金庫法施行規則 → 1 dst)**: accept **8** (23 target nodes); strictly hold **0** (none).
- **6108 (`414AC0000000087` 使用済自動車の再資源化等に関する法律 → 2 dst)**: accept **8** (18 target nodes); strictly hold **0** (none).
- **6109 (`414M60000008013` 住民基本台帳法別表第一から別表第六までの総務省令で定める事務を定める省令 → 2 dst)**: accept **8** (20 target nodes); strictly hold **0** (none).
- **6110 (`414M60000800066` 都市再生特別措置法施行規則 → 3 dst)**: accept **8** (34 target nodes); strictly hold **0** (none).
- **6111 (`415CO0000000329` 独立行政法人水資源機構法施行令 → 2 dst)**: accept **10** (25 target nodes); strictly hold **0** (none).
- **6112 (`416M60000002107` 信託業法施行規則 → 3 dst)**: accept **8** (41 target nodes); strictly hold **0** (none).
- **6113 (`416M60000202007` 農水産業協同組合の金融機能の強化のための特別措置に関する命令 → 1 dst)**: accept **11** (46 target nodes); strictly hold **0** (none).
- **6114 (`417AC0000000085` 物資の流通の効率化に関する法律 → 6 dst)**: accept **8** (36 target nodes); strictly hold **0** (none).
- **6115 (`417M60000010018` 不動産登記規則 → 2 dst)**: accept **10** (30 target nodes); strictly hold **0** (none).
- **6116 (`417M60000200032` 動物用医療機器の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **8** (72 target nodes); strictly hold **0** (none).
- **6117 (`418AC0000000048` 一般社団法人及び一般財団法人に関する法律 → 5 dst)**: accept **9** (59 target nodes); strictly hold **0** (none).
- **6118 (`418AC0000000050` 一般社団法人及び一般財団法人に関する法律及び公益社団法人及び公益財団法人の認定等に関する法律の施行に伴う関係法律の整備等に関する法律 → 1 dst)**: accept **10** (40 target nodes); strictly hold **0** (none).
- **6119 (`418AC0000000108` 信託法 → 2 dst)**: accept **11** (47 target nodes); strictly hold **0** (none).
- **6120 (`419AC1000000051` 日本国憲法の改正手続に関する法律 → 3 dst)**: accept **10** (27 target nodes); strictly hold **0** (none).
- **6121 (`419M60000002059` 有価証券の取引等の規制に関する内閣府令 → 1 dst)**: accept **10** (82 target nodes); strictly hold **0** (none).
- **6122 (`419M60000800080` 地域公共交通の活性化及び再生に関する法律施行規則 → 3 dst)**: accept **10** (27 target nodes); strictly hold **0** (none).
- **6123 (`422CO0000000135` 日本国憲法の改正手続に関する法律施行令 → 2 dst)**: accept **10** (24 target nodes); strictly hold **0** (none).
- **6124 (`423AC0000000039` 株式会社国際協力銀行法 → 1 dst)**: accept **8** (8 target nodes); strictly hold **0** (none).
- **6125 (`425CO0000000326` 海賊多発海域における日本船舶の警備に関する特別措置法施行令 → 3 dst)**: accept **10** (16 target nodes); strictly hold **0** (none).
- **6126 (`426CO0000000213` 子ども・子育て支援法施行令 → 2 dst)**: accept **8** (75 target nodes); strictly hold **0** (none).
- **6127 (`426M60000200061` 動物用再生医療等製品の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **8** (72 target nodes); strictly hold **0** (none).
- **6128 (`428M60000400023` みなし小売電気事業者特定小売供給約款料金算定規則 → 1 dst)**: accept **8** (104 target nodes); strictly hold **0** (none).
- **6129 (`430AC0000000080` 特定複合観光施設区域整備法 → 2 dst)**: accept **8** (10 target nodes); strictly hold **0** (none).
- **6130 (`503M60000800068` 国土交通省の所管する法律の規定に基づく立入検査等の際に携帯する職員の身分を示す証明書の様式に関する省令 → 6 dst)**: accept **8** (8 target nodes); strictly hold **0** (none).
- **6131 (`506M60004008009` 行政手続における特定の個人を識別するための番号の利用等に関する法律第十九条第八号に基づく利用特定個人情報の提供に関する命令 → 6 dst)**: accept **8** (14 target nodes); strictly hold **0** (none).
- **6132 (`507AC0000000026` 日本国の自衛隊と我が国以外の締約国の軍隊との間における相互のアクセス及び協力の円滑化に関する日本国と我が国以外の締約国との間の協定の実施に関する法律 → 1 dst)**: accept **8** (30 target nodes); strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **939** unique IDs (`W339-01`: 66, `W339-03`: 332, `W339-04`: 406, `W339-05`: 17, `W339-06`: 118; structure classes: `S1_article_range`: 320, `S4_kakugo`: 134, `S6_subunit_list`: 126, `S7_node_exclusion_paren`: 70, `S8_node_limitation_paren`: 70, `S2_para_range`: 67, `S9_node_inclusion_paren`: 56, `S13_range_with_modifier`: 53, `S3_item_range`: 40, `S10_node_mixed_paren`: 2, `S5_kakukou`: 1; layers: `MainProvision`: 939).
- Schema v2 target nodes: **4,507** (article 2471 / paragraph 526 / item 1510); deleted skips 15 (article 12 / item 3); modifiers 298.
- Audit-only partitions: **0**; 110 adopting partitions. Strictly held in this round: **0**. No guesses, exclusions, or reclassifications.
- `pending339.tsv` / `open339.bin`: **108,127** (`pending338` 109,066 minus 939).
- `round339.bin`: **180,042** rows (`存在` 170,625 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v2 rows 2,817 (V2M01 939 + V2M02 939 + V2M03 939), Schema v1 rows 177,225 (byte-unchanged).

## Editions and verification

All 204 union pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 204; EC#10 unused). Every anchor and node article is read from both the API and the legacy XML and must agree; each skipped article is a deleted article in both and each skipped item is a deleted item in both. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round339.lean` (`22,085,733` B; theorems `house` 1, `section` 1, `structure` 43, `vnode` 5, `vnode_skipped_absent` 5, `vnode_skipped_item_not_needed` 2, `xml` 8) twice, independently, with exit code 0 (`Run 1: 5.4718s`, `Run 2: 4.7001s`).
