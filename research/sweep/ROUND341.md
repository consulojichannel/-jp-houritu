# Round 341 formal integration

[前次の未確定スナップショット](../../data/open340.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/a22a9973a358e9539a50acce9dcdc5ba49ea117e/data/round341.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/a22a9973a358e9539a50acce9dcdc5ba49ea117e/data/open341.bin)

Formal Lean 4.12.0 proof verified (`Round341.lean` SHA-256 `d7689f8e4ae4a2a2d130e4a920fa898f9c524c7b32c104fd9d19aee7fac76096`, `round341.bin` SHA-256 `68a615cbbc99a3a9e3129936eb1287db96b2b50bd35f37945fd047265c1e425d`, `open341.bin` SHA-256 `85c018870cd7b2ef06f8026476438b213da4cf0269c086cfe984d11c3b471419`, `round341heads.bin` SHA-256 `0411cd4d0b758a6e3c82d2a80abd37d975abe33ad101f0b777716403afa92dd5`, independent 2-run exit code 0). Parent inputs match R340 published state (`pending340.tsv` `d3a809d2c9b60fb4f8eeae0f426b62ae7b8b074f09a643785a64043cfb5b13d8`, `open340.bin` `ccaffd3629a43b729bd062fae77f2ec05b1083d789e580608a39b9040a4fbeb5`, `round340.bin` `8b4ce7f238c12897b9506b755bbdde33609d96173898788e426e36ec4b639e4e`). Round 341 -- the **51st consecutive release** -- integrates the fifth wave **`V2M05`** of the 7-wave Schema v2 master plan (`schema_v2_6598_master_plan.json`; wave groups W1_0135 379, W2_0215 420, W3_0315 140): **939** unconditional primary-source confirmed citations whose destination is a range / list / parenthesised multi-node expression, expanded to **3,924 target nodes** (5 rows skip 5 deleted nodes, never interpolated: 4 articles on 2 new coordinates -- `336M50000100001` Arts. 44 and 58 -- and 1 item on 1 new coordinate -- `325AC0000000226` Art. 72-2 para. 10 item 4; 386 modifiers), from 42 source laws to 98 destination laws on 103 catalogue current revisions (412 same-law + 527 cross-law; MainProvision 939, original SupplProvision 0), reducing remaining unconfirmed to **106,249 -- below 107,000** and lifting the cumulative round ledger to **181,920 rows**. Structure classes (11): 344 `S1_article_range`, 123 `S6_subunit_list`, 121 `S4_kakugo`, 76 `S7_node_exclusion_paren`, 67 `S13_range_with_modifier`, 65 `S2_para_range`, 58 `S8_node_limitation_paren`, 45 `S9_node_inclusion_paren`, 38 `S3_item_range`, 1 `S10_node_mixed_paren`, 1 `S5_kakukou`. Each row is published as an ordinary `存在` row on its anchor article plus `schema_version = 2` and the compact `v2` payload; every row of `round340.bin` (177,225 Schema v1 + 939 V2M01 + 939 V2M02 + 939 V2M03 + 939 V2M04 Schema v2) is byte-unchanged (re-serialising `round341.bin` without the 939 V2M05 rows reproduces `round340.bin` byte-for-byte). 30 rows touch the EC#10 known matched=0 law `340CO0000000097` (法人税法施行令, revision `340CO0000000097_20261211_508CO0000000094`; 29 source rows + 1 cross-law destination row `JP261214-322544`): it is read through the known-diff exemption (`known_diff_only:article5+suppl_api_only=['令和八年一一月二七日政令第三六三号']`), and none of the 55 touched articles (source 25 / destination 30) is Article 5, the known API/legacy difference; every touched article reads identically from the API and the legacy XML. `round341heads.bin` registers the paragraph / item structure of every target-node article, and `Round341.lean` proves all V2M01..V2M05 node coordinates (`vnode`) next to the v1 groups, that all 10 skipped deleted article coordinates are absent, and that none of the 7 deleted item coordinates is a required node. Both tracks of the unchanged Schema v2 stage (`v2_engine/`, engine_sig `ae5837d60f7e2a99`; Track P `sources.sqlite` + regex, Track I `laws.zip` + no-`re` code-point tokenizer; owner modes 17, eval modes `full_auto_ec1_182` 670, `proved_owner_ec119_182` 269) re-derive the destination law, anchor and every node from the pinned XML under the unified EC#1..EC#182 guard suite; strictly held: **0** -- exactly as the V2M05 prep predicted (939/0, zero divergence). Resolution logs are byte-identical to each other and to the sealed prep replica (`76089e01b3a6d5fc…`), all 168 run outputs are byte-identical, and the R341 code reproduces the sealed R340 V2M04 (939/0), R339 V2M03 (939/0), R338 V2M02 (939/0), R337 V2M01 (939/0), R336 H01–H05 (532/0), R335 (1,084/0), R334 (1,085/0), R333 (1,085/0), R332 (1,085/0), R331 (1,376/11), R330 (1,103/8), R329 (1,094/5), R328 (1,071/25), R327 (1,033/20), R326 (1,111/6), R325 (1,083/17), R324 (1,065/11), R323 (1,000/12), W322 (214/3), W321 (275/7), W320 (204/1), W319 (312/1), W318 (155/0), W317 (157/0) and W316 (146/69) bundles byte-for-byte. No destination title is catalogue-shared (`DUP_EXPECTED = {}`); no literal-only divergence (`SPEC_LITERAL_ONLY_OK = {}`); no new sub-article part node (`PART_NODES_EXPECT = {}`; the R340 proviso row stays valid). The Japanese hold-reason map is the R340 302-code map byte-for-byte (0 new codes, KeyError 0). `egov_v2/future_wave_preflight.py` keeps its 3,158 registered revisions, 57 `S:` probes, the `OS:9` probe, the `H:/P:/D:` projection and the V2M01–V2M04 probes byte-unchanged, registers 1 new revision (+6 article probes) and extends 72 existing revisions (+912 probes), 3,159 revisions in total, prefers the SHA-256 signed `v2m05_preflight_meta.json` (manifest binding + detached signature + payload hash) and still fails closed when a manifest-registered meta file is missing (`v2_meta_file_missing`). Live Wave 341 preflight `preflight_ready` (103 current pins, 1,742 v2 probes verified, 16/16 invalid inputs rejected). Formal designs: `design6310.md`..`design6351.md` (42).

## Decisions

- **6310 (`139M10000200027` 国有林野台帳規程 → 1 dst)**: accept **2** (10 target nodes); strictly hold **0** (none).
- **6311 (`322AC0000000132` 農業協同組合法 → 5 dst)**: accept **20** (59 target nodes); strictly hold **0** (none).
- **6312 (`323AC0000000130` 船員職業安定法 → 6 dst)**: accept **18** (43 target nodes); strictly hold **0** (none).
- **6313 (`323AC0000000205` 医療法 → 3 dst)**: accept **20** (116 target nodes); strictly hold **0** (none).
- **6314 (`324AC0000000181` 中小企業等協同組合法 → 5 dst)**: accept **29** (105 target nodes); strictly hold **0** (none).
- **6315 (`325AC0000000226` 地方税法 → 11 dst)**: accept **30** (106 target nodes); strictly hold **0** (none).
- **6316 (`325AC0000000239` 商品先物取引法 → 3 dst)**: accept **21** (85 target nodes); strictly hold **0** (none).
- **6317 (`325AC1000000100` 公職選挙法 → 2 dst)**: accept **21** (51 target nodes); strictly hold **0** (none).
- **6318 (`325CO0000000089` 公職選挙法施行令 → 4 dst)**: accept **28** (80 target nodes); strictly hold **0** (none).
- **6319 (`325CO0000000338` 建築基準法施行令 → 2 dst)**: accept **22** (61 target nodes); strictly hold **0** (none).
- **6320 (`326AC1000000238` 信用金庫法 → 5 dst)**: accept **23** (80 target nodes); strictly hold **0** (none).
- **6321 (`327AC0000000299` 輸出入取引法 → 2 dst)**: accept **20** (65 target nodes); strictly hold **0** (none).
- **6322 (`328AC0000000007` 酒税の保全及び酒類業組合等に関する法律 → 3 dst)**: accept **17** (75 target nodes); strictly hold **0** (none).
- **6323 (`328AC0100000227` 労働金庫法 → 5 dst)**: accept **21** (73 target nodes); strictly hold **0** (none).
- **6324 (`329AC0000000165` 自衛隊法 → 4 dst)**: accept **19** (83 target nodes); strictly hold **0** (none).
- **6325 (`332AC0000000185` 中小企業団体の組織に関する法律 → 1 dst)**: accept **31** (203 target nodes); strictly hold **0** (none).
- **6326 (`332M50000040015` 租税特別措置法施行規則 → 7 dst)**: accept **27** (86 target nodes); strictly hold **0** (none).
- **6327 (`334AC0000000127` 商標法 → 2 dst)**: accept **24** (124 target nodes); strictly hold **0** (none).
- **6328 (`336AC0000000081` 技術研究組合法 → 3 dst)**: accept **28** (90 target nodes); strictly hold **0** (none).
- **6329 (`336M50000100001` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行規則 → 1 dst)**: accept **29** (339 target nodes); strictly hold **0** (none).
- **6330 (`337CO0000000227` 外国居住者等の所得に対する相互主義による所得税等の非課税等に関する法律施行令 → 1 dst)**: accept **17** (82 target nodes); strictly hold **0** (none).
- **6331 (`337M50004000003` 宅地造成及び特定盛土等規制法施行規則 → 2 dst)**: accept **17** (80 target nodes); strictly hold **0** (none).
- **6332 (`340CO0000000096` 所得税法施行令 → 2 dst)**: accept **18** (66 target nodes); strictly hold **0** (none).
- **6333 (`340CO0000000097` 法人税法施行令 → 5 dst)**: accept **29** (118 target nodes); strictly hold **0** (none).
- **6334 (`340M50000040011` 所得税法施行規則 → 3 dst)**: accept **27** (94 target nodes); strictly hold **0** (none).
- **6335 (`340M50000040012` 法人税法施行規則 → 3 dst)**: accept **17** (76 target nodes); strictly hold **0** (none).
- **6336 (`345M50000400097` ガス事業法施行規則 → 3 dst)**: accept **21** (84 target nodes); strictly hold **0** (none).
- **6337 (`346M50000100035` 廃棄物の処理及び清掃に関する法律施行規則 → 2 dst)**: accept **22** (77 target nodes); strictly hold **0** (none).
- **6338 (`347M50002000032` 労働安全衛生規則 → 2 dst)**: accept **21** (129 target nodes); strictly hold **0** (none).
- **6339 (`351CO0000000295` 特定商取引に関する法律施行令 → 1 dst)**: accept **19** (58 target nodes); strictly hold **0** (none).
- **6340 (`353AC0000000036` 森林組合法 → 3 dst)**: accept **22** (116 target nodes); strictly hold **0** (none).
- **6341 (`358AC1000000032` 貸金業法 → 1 dst)**: accept **22** (32 target nodes); strictly hold **0** (none).
- **6342 (`361M50000400088` コンビナート等保安規則 → 3 dst)**: accept **23** (85 target nodes); strictly hold **0** (none).
- **6343 (`407CO0000000425` 保険業法施行令 → 3 dst)**: accept **29** (84 target nodes); strictly hold **0** (none).
- **6344 (`410M50000010047` 投資事業有限責任組合契約及び有限責任事業組合契約登記規則 → 1 dst)**: accept **20** (121 target nodes); strictly hold **0** (none).
- **6345 (`412CO0000000479` 資産の流動化に関する法律施行令 → 4 dst)**: accept **32** (84 target nodes); strictly hold **0** (none).
- **6346 (`414M60001000029` 土壌汚染対策法施行規則 → 1 dst)**: accept **20** (160 target nodes); strictly hold **0** (none).
- **6347 (`416M60000002067` 金融機能の強化のための特別措置に関する内閣府令 → 4 dst)**: accept **31** (105 target nodes); strictly hold **0** (none).
- **6348 (`431CO0000000072` 特定複合観光施設区域整備法施行令 → 4 dst)**: accept **18** (117 target nodes); strictly hold **0** (none).
- **6349 (`503M60000A00006` 畜舎等の建築等及び利用の特例に関する法律施行規則 → 2 dst)**: accept **19** (48 target nodes); strictly hold **0** (none).
- **6350 (`503M62000000001` カジノ管理委員会関係特定複合観光施設区域整備法施行規則 → 3 dst)**: accept **19** (51 target nodes); strictly hold **0** (none).
- **6351 (`504M60004008001` 地方公共団体情報システムの標準化に関する法律第二条第一項に規定する標準化対象事務を定める政令に規定するデジタル庁令・総務省令で定める事務を定める命令 → 10 dst)**: accept **26** (123 target nodes); strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **939** unique IDs (`W341-01`: 83, `W341-03`: 401, `W341-04`: 334, `W341-05`: 11, `W341-06`: 110; structure classes: `S1_article_range`: 344, `S6_subunit_list`: 123, `S4_kakugo`: 121, `S7_node_exclusion_paren`: 76, `S13_range_with_modifier`: 67, `S2_para_range`: 65, `S8_node_limitation_paren`: 58, `S9_node_inclusion_paren`: 45, `S3_item_range`: 38, `S10_node_mixed_paren`: 1, `S5_kakukou`: 1; layers: `MainProvision`: 939).
- Schema v2 target nodes: **3,924** (article 2396 / paragraph 626 / item 902); deleted skips 5 (article 4 / item 1); modifiers 386.
- Audit-only partitions: **0**; 42 adopting partitions. Strictly held in this round: **0**. No guesses, exclusions, or reclassifications.
- `pending341.tsv` / `open341.bin`: **106,249** (`pending340` 107,188 minus 939).
- `round341.bin`: **181,920** rows (`存在` 172,503 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v2 rows 4,695 (V2M01 939 + V2M02 939 + V2M03 939 + V2M04 939 + V2M05 939), Schema v1 rows 177,225 (byte-unchanged).

## Editions and verification

All 103 union pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for 102; the EC#10 exemption `340CO0000000097` differs only in Article 5 and one API-only amendment SupplProvision, and Article 5 is never touched). Every anchor and node article is read from both the API and the legacy XML and must agree; each skipped article / item is deleted in both. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round341.lean` (`24,236,936` B; theorems `house` 1, `section` 1, `structure` 44, `vnode` 8, `vnode_skipped_absent` 8, `vnode_skipped_item_not_needed` 2, `xml` 8) twice, independently, with exit code 0 (`Run 1: 5.4390s`, `Run 2: 4.8397s`).
