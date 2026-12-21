# Round 342 formal integration

[前次の未確定スナップショット](../../data/open341.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/round342.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/open342.bin)

Formal Lean 4.12.0 proof verified (`Round342.lean` SHA-256 `2e3ba85d7696184ffaf12b6e29447a8b9c230c62eb71cb3da77cb1d3dd359b83`, `round342.bin` SHA-256 `28c763fc03b06e03b0330aff37ea9d989239933d9302804db83093a26fe8afc3`, `open342.bin` SHA-256 `2961120b7891224827c9aaab0fd8b60956eabf2a93d42cab341b7d553079ec41`, `round342heads.bin` SHA-256 `0f6bf40e7cf28385781fc374ed6a495c55806557d4ed296384e6e84368e75b7a`, independent 2-run exit code 0). Parent inputs match R341 published state (`pending341.tsv` `9dfaccce28296c2a407b282f1bbf996b07fd9dc9d48ef28e19568a19b2fb47f3`, `open341.bin` `85c018870cd7b2ef06f8026476438b213da4cf0269c086cfe984d11c3b471419`, `round341.bin` `68a615cbbc99a3a9e3129936eb1287db96b2b50bd35f37945fd047265c1e425d`). Round 342 -- the **52nd consecutive release** -- integrates the sixth wave **`V2M06`** of the 7-wave Schema v2 master plan (`schema_v2_6598_master_plan.json`; wave groups W1_0135 305, W2_0215 467, W3_0315 167): **939** unconditional primary-source confirmed citations whose destination is a range / list / parenthesised multi-node expression, expanded to **4,384 target nodes** (11 rows skip 13 deleted nodes, never interpolated: 12 articles on 4 new coordinates -- `138AC0000000053` Art. 54, `212IO0000000369` Art. 10-3, `337M5000008A001` Arts. 157 and 158 -- and 1 item on 1 new coordinate -- `357M50000040013` Art. 4-5 para. 2 item 25; 258 modifiers), from 69 source laws to 119 destination laws on 130 catalogue current revisions (578 same-law + 361 cross-law; MainProvision 930, original SupplProvision 9 [`419M60000100140` 附則第2条〜第5条, preflight probes `OS:2`..`OS:5`]), reducing remaining unconfirmed to **105,310 -- below 106,000** and lifting the cumulative round ledger to **182,859 rows**. Structure classes (10): 238 `S1_article_range`, 185 `S4_kakugo`, 134 `S6_subunit_list`, 101 `S2_para_range`, 76 `S13_range_with_modifier`, 72 `S7_node_exclusion_paren`, 56 `S3_item_range`, 55 `S9_node_inclusion_paren`, 18 `S8_node_limitation_paren`, 4 `S10_node_mixed_paren`. Each row is published as an ordinary `存在` row on its anchor article plus `schema_version = 2` and the compact `v2` payload; every row of `round341.bin` (177,225 Schema v1 + 939 V2M01 + 939 V2M02 + 939 V2M03 + 939 V2M04 + 939 V2M05 Schema v2) is byte-unchanged (re-serialising `round342.bin` without the 939 V2M06 rows reproduces `round341.bin` byte-for-byte). Two rows (`JP261214-604357` → `344AC0000000038` Art. 51 para. 1, `JP261214-604368` → `409AC0000000049` Art. 179 para. 1) designate the **latter sentence (`後段`)** of a two-sentence paragraph: the part node is accepted only on this whitelist after both the API and the legacy XML show exactly two non-proviso sentences with identical latter-sentence text, and the citing literal itself reads 「…項後段」; together with the carried R340 proviso coordinate, 3 part coordinates are verified. Four rows carry a bungo katakana-`ノ` branch literal (`第二条ノ五`, `第十条ノ五`, `第十条ノ十一`, `第十条ノ十二`) whose v1 projection token stopped before `ノ`; the published literal is the XML-derived one (`SPEC_LITERAL_ONLY_OK`, direct paragraph / item equal). The EC#10 known matched=0 law `340CO0000000097` is not touched (all 130 revisions matched). `round342heads.bin` registers the paragraph / item structure of every target-node article (original supplementary provisions under the `S` prefix), and `Round342.lean` proves all V2M01..V2M06 node coordinates (`vnode`) next to the v1 groups, that all 14 skipped deleted article coordinates are absent, and that none of the 8 deleted item coordinates is a required node. Both tracks of the unchanged Schema v2 stage (`v2_engine/`, engine_sig `ae5837d60f7e2a99`; Track P `sources.sqlite` + regex, Track I `laws.zip` + no-`re` code-point tokenizer; owner modes 19, eval modes `full_auto_ec1_182` 732, `proved_owner_ec119_182` 207) re-derive the destination law, anchor and every node from the pinned XML under the unified EC#1..EC#182 guard suite; strictly held: **0** -- exactly as the V2M06 prep predicted (939/0, zero divergence). Resolution logs are byte-identical to each other and to the sealed prep replica (`3fce823e707aea57…`), all 276 run outputs are byte-identical, and the R342 code reproduces the sealed R341 V2M05 (939/0), R340 V2M04 (939/0), R339 V2M03 (939/0), R338 V2M02 (939/0), R337 V2M01 (939/0), R336 H01–H05 (532/0), R335 (1,084/0), R334 (1,085/0), R333 (1,085/0), R332 (1,085/0), R331 (1,376/11), R330 (1,103/8), R329 (1,094/5), R328 (1,071/25), R327 (1,033/20), R326 (1,111/6), R325 (1,083/17), R324 (1,065/11), R323 (1,000/12), W322 (214/3), W321 (275/7), W320 (204/1), W319 (312/1), W318 (155/0), W317 (157/0) and W316 (146/69) bundles byte-for-byte. No destination title is catalogue-shared (`DUP_EXPECTED = {}`). The Japanese hold-reason map is the R341 302-code map byte-for-byte (0 new codes, KeyError 0). `egov_v2/future_wave_preflight.py` keeps its 3,159 registered revisions, 57 `S:` probes, the `OS:9` probe, the `H:/P:/D:` projection and the V2M01–V2M05 probes byte-unchanged, registers 3 new revisions (+21 article probes) and extends 85 existing revisions (+932 probes incl. the original-SupplProvision uniqueness probes `OS:2`..`OS:5`, `OS:` 1 → 5), 3,162 revisions in total, prefers the SHA-256 signed `v2m06_preflight_meta.json` (manifest binding + detached signature + payload hash) and still fails closed when a manifest-registered meta file is missing (`v2_meta_file_missing`). Live Wave 342 preflight `preflight_ready` (130 current pins, 1,612 v2 probes verified, 16/16 invalid inputs rejected). Formal designs: `design6352.md`..`design6420.md` (69).

## Decisions

- **6352 (`138AC0000000053` 鉄道抵当法 → 1 dst)**: accept **9** (53 target nodes); strictly hold **0** (none).
- **6353 (`211AC0000000070` 健康保険法 → 1 dst)**: accept **15** (60 target nodes); strictly hold **0** (none).
- **6354 (`212IO0000000369` 恩給給与規則 → 1 dst)**: accept **15** (110 target nodes); strictly hold **0** (none).
- **6355 (`314AC0000000073` 船員保険法 → 3 dst)**: accept **13** (39 target nodes); strictly hold **0** (none).
- **6356 (`321AC0000000040` 企業再建整備法 → 3 dst)**: accept **16** (57 target nodes); strictly hold **0** (none).
- **6357 (`322M40000080011` 学校教育法施行規則 → 1 dst)**: accept **12** (66 target nodes); strictly hold **0** (none).
- **6358 (`323AC0000000200` 消費生活協同組合法 → 3 dst)**: accept **16** (63 target nodes); strictly hold **0** (none).
- **6359 (`323CO0000000074` 児童福祉法施行令 → 2 dst)**: accept **13** (134 target nodes); strictly hold **0** (none).
- **6360 (`323M40000100050` 医療法施行規則 → 1 dst)**: accept **11** (63 target nodes); strictly hold **0** (none).
- **6361 (`324AC0000000195` 土地改良法 → 2 dst)**: accept **14** (64 target nodes); strictly hold **0** (none).
- **6362 (`325CO0000000245` 地方税法施行令 → 4 dst)**: accept **13** (88 target nodes); strictly hold **0** (none).
- **6363 (`325CO0000000323` 火薬類取締法施行令 → 1 dst)**: accept **14** (31 target nodes); strictly hold **0** (none).
- **6364 (`325M50000400088` 火薬類取締法施行規則 → 1 dst)**: accept **13** (89 target nodes); strictly hold **0** (none).
- **6365 (`327AC1000000028` 漁船損害等補償法 → 3 dst)**: accept **11** (42 target nodes); strictly hold **0** (none).
- **6366 (`333CO0000000033` 銃砲刀剣類所持等取締法施行令 → 4 dst)**: accept **12** (26 target nodes); strictly hold **0** (none).
- **6367 (`333CO0000000043` 中小企業等協同組合法施行令 → 2 dst)**: accept **12** (35 target nodes); strictly hold **0** (none).
- **6368 (`333CO0000000207` 国家公務員共済組合法施行令 → 3 dst)**: accept **16** (70 target nodes); strictly hold **0** (none).
- **6369 (`334AC0000000121` 特許法 → 2 dst)**: accept **16** (66 target nodes); strictly hold **0** (none).
- **6370 (`334M50000002055` 危険物の規制に関する規則 → 1 dst)**: accept **13** (46 target nodes); strictly hold **0** (none).
- **6371 (`334M50002000023` 中小企業退職金共済法施行規則 → 2 dst)**: accept **15** (36 target nodes); strictly hold **0** (none).
- **6372 (`335AC0000000145` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律 → 1 dst)**: accept **11** (33 target nodes); strictly hold **0** (none).
- **6373 (`335CO0000000042` 商標登録令 → 1 dst)**: accept **11** (44 target nodes); strictly hold **0** (none).
- **6374 (`335M50000002060` 道路交通法施行規則 → 3 dst)**: accept **15** (55 target nodes); strictly hold **0** (none).
- **6375 (`335M50000400010` 特許法施行規則 → 2 dst)**: accept **13** (23 target nodes); strictly hold **0** (none).
- **6376 (`337AC1000000141` 商店街振興組合法 → 2 dst)**: accept **11** (27 target nodes); strictly hold **0** (none).
- **6377 (`337CO0000000016` 宅地造成及び特定盛土等規制法施行令 → 1 dst)**: accept **11** (65 target nodes); strictly hold **0** (none).
- **6378 (`337CO0000000352` 地方公務員等共済組合法施行令 → 2 dst)**: accept **11** (40 target nodes); strictly hold **0** (none).
- **6379 (`337M5000008A001` 地方公務員等共済組合法施行規程 → 3 dst)**: accept **13** (69 target nodes); strictly hold **0** (none).
- **6380 (`339CO0000000383` 宅地建物取引業法施行令 → 3 dst)**: accept **12** (43 target nodes); strictly hold **0** (none).
- **6381 (`340CO0000000014` 河川法施行令 → 2 dst)**: accept **14** (42 target nodes); strictly hold **0** (none).
- **6382 (`340M50004000007` 河川法施行規則 → 3 dst)**: accept **12** (42 target nodes); strictly hold **0** (none).
- **6383 (`344M50000048001` 租税条約等の実施に伴う所得税法、法人税法及び地方税法の特例等に関する法律の施行に関する省令 → 2 dst)**: accept **15** (47 target nodes); strictly hold **0** (none).
- **6384 (`345AC0000000137` 廃棄物の処理及び清掃に関する法律 → 1 dst)**: accept **13** (47 target nodes); strictly hold **0** (none).
- **6385 (`350M50002000003` 雇用保険法施行規則 → 3 dst)**: accept **16** (60 target nodes); strictly hold **0** (none).
- **6386 (`357M50000040010` 銀行法施行規則 → 3 dst)**: accept **15** (41 target nodes); strictly hold **0** (none).
- **6387 (`357M50000040013` 長期信用銀行法施行規則 → 3 dst)**: accept **12** (36 target nodes); strictly hold **0** (none).
- **6388 (`357M50000040015` 信用金庫法施行規則 → 2 dst)**: accept **13** (39 target nodes); strictly hold **0** (none).
- **6389 (`357M50002040001` 労働金庫法施行規則 → 2 dst)**: accept **13** (57 target nodes); strictly hold **0** (none).
- **6390 (`363CO0000000360` 消費税法施行令 → 4 dst)**: accept **13** (63 target nodes); strictly hold **0** (none).
- **6391 (`406CO0000000265` 行政手続法施行令 → 8 dst)**: accept **15** (21 target nodes); strictly hold **0** (none).
- **6392 (`409M50000100028` 医薬品の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **16** (148 target nodes); strictly hold **0** (none).
- **6393 (`410AC0000000090` 投資事業有限責任組合契約に関する法律 → 3 dst)**: accept **14** (88 target nodes); strictly hold **0** (none).
- **6394 (`411M50004000013` 建築基準法に基づく指定建築基準適合判定資格者検定機関等に関する省令 → 1 dst)**: accept **16** (78 target nodes); strictly hold **0** (none).
- **6395 (`412M50004000020` 住宅の品質確保の促進等に関する法律施行規則 → 1 dst)**: accept **12** (99 target nodes); strictly hold **0** (none).
- **6396 (`414AC0000000022` 都市再生特別措置法 → 7 dst)**: accept **15** (48 target nodes); strictly hold **0** (none).
- **6397 (`415AC0000000057` 個人情報の保護に関する法律 → 1 dst)**: accept **16** (35 target nodes); strictly hold **0** (none).
- **6398 (`416M60000102007` 労働金庫及び労働金庫連合会の金融機能の強化のための特別措置に関する命令 → 2 dst)**: accept **16** (62 target nodes); strictly hold **0** (none).
- **6399 (`416M60000200107` 動物用医薬品等取締規則 → 2 dst)**: accept **15** (80 target nodes); strictly hold **0** (none).
- **6400 (`417AC0000000086` 会社法 → 6 dst)**: accept **12** (51 target nodes); strictly hold **0** (none).
- **6401 (`417CO0000000011` 船舶登記令 → 2 dst)**: accept **16** (47 target nodes); strictly hold **0** (none).
- **6402 (`417M60000100036` 医療機器の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **17** (150 target nodes); strictly hold **0** (none).
- **6403 (`417M60000200040` 動物用医薬品等手数料規則 → 1 dst)**: accept **17** (34 target nodes); strictly hold **0** (none).
- **6404 (`419M60000100140` 高齢者の医療の確保に関する法律による保険者の前期高齢者交付金等の額の算定等に関する省令 → 1 dst)**: accept **13** (47 target nodes); strictly hold **0** (none).
- **6405 (`420M60000010048` 一般社団法人等登記規則 → 1 dst)**: accept **15** (100 target nodes); strictly hold **0** (none).
- **6406 (`422CO0000000067` 租税特別措置の適用状況の透明化等に関する法律施行令 → 1 dst)**: accept **13** (74 target nodes); strictly hold **0** (none).
- **6407 (`423AC0000000040` 東日本大震災に対処するための特別の財政援助及び助成に関する法律 → 9 dst)**: accept **14** (32 target nodes); strictly hold **0** (none).
- **6408 (`423AC0000000117` 東日本大震災からの復興のための施策を実施するために必要な財源の確保に関する特別措置法 → 3 dst)**: accept **13** (40 target nodes); strictly hold **0** (none).
- **6409 (`423CO0000000132` 東日本大震災に対処するための特別の財政援助及び助成に関する法律の農林水産省関係規定の施行等に関する政令 → 1 dst)**: accept **14** (28 target nodes); strictly hold **0** (none).
- **6410 (`425AC0000000098` 産業競争力強化法 → 2 dst)**: accept **12** (50 target nodes); strictly hold **0** (none).
- **6411 (`426M6000000A003` 行政手続における特定の個人を識別するための番号の利用等に関する法律施行規則 → 4 dst)**: accept **12** (24 target nodes); strictly hold **0** (none).
- **6412 (`426M60000100089` 再生医療等製品の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **17** (150 target nodes); strictly hold **0** (none).
- **6413 (`428M60000400022` 一般送配電事業託送供給等約款料金算定規則 → 1 dst)**: accept **12** (184 target nodes); strictly hold **0** (none).
- **6414 (`430M60000100151` 年金生活者支援給付金の支給に関する法律施行規則 → 1 dst)**: accept **13** (39 target nodes); strictly hold **0** (none).
- **6415 (`430M60001FCA001` 産業競争力強化法施行規則 → 1 dst)**: accept **12** (80 target nodes); strictly hold **0** (none).
- **6416 (`431M60000010027` 地方出入国在留管理局組織規則 → 1 dst)**: accept **17** (302 target nodes); strictly hold **0** (none).
- **6417 (`431M60000080005` 重要文化財保存活用計画等の認定等に関する省令 → 1 dst)**: accept **12** (36 target nodes); strictly hold **0** (none).
- **6418 (`502AC1000000078` 労働者協同組合法 → 2 dst)**: accept **15** (40 target nodes); strictly hold **0** (none).
- **6419 (`503M60000002035` 金融サービス仲介業者等に関する内閣府令 → 1 dst)**: accept **13** (73 target nodes); strictly hold **0** (none).
- **6420 (`506AC0000000052` 事業性融資の推進等に関する法律 → 1 dst)**: accept **12** (33 target nodes); strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **939** unique IDs (`W342-01`: 85, `W342-02`: 1, `W342-03`: 426, `W342-04`: 315, `W342-05`: 2, `W342-06`: 109, `W342-07`: 1; structure classes: `S1_article_range`: 238, `S4_kakugo`: 185, `S6_subunit_list`: 134, `S2_para_range`: 101, `S13_range_with_modifier`: 76, `S7_node_exclusion_paren`: 72, `S3_item_range`: 56, `S9_node_inclusion_paren`: 55, `S8_node_limitation_paren`: 18, `S10_node_mixed_paren`: 4; layers: `MainProvision`: 930, original `SupplProvision`: 9).
- Schema v2 target nodes: **4,384** (article 1919 / paragraph 809 / item 1656; part `後段` 2); deleted skips 13 (article 12 / item 1); modifiers 258.
- Audit-only partitions: **0**; 69 adopting partitions. Strictly held in this round: **0**. No guesses, exclusions, or reclassifications.
- `pending342.tsv` / `open342.bin`: **105,310** (`pending341` 106,249 minus 939).
- `round342.bin`: **182,859** rows (`存在` 173,442 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v2 rows 5,634 (V2M01 939 + V2M02 939 + V2M03 939 + V2M04 939 + V2M05 939 + V2M06 939), Schema v1 rows 177,225 (byte-unchanged).

## Editions and verification

All 130 union pinned current editions record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 130). Every anchor and node article is read from both the API and the legacy XML and must agree (original supplementary-provision articles from the unique original `SupplProvision` of both); each skipped article / item is deleted in both. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round342.lean` (`25,381,910` B; theorems `house` 1, `section` 1, `structure` 44, `vnode` 9, `vnode_skipped_absent` 9, `vnode_skipped_item_not_needed` 3, `xml` 8) twice, independently, with exit code 0 (`Run 1: 5.7259s`, `Run 2: 5.0685s`).
