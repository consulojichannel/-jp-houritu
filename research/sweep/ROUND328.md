# Round 328 formal integration

[前次の未確定スナップショット](../../data/open327.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/round328.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/open328.bin)

Formal Lean 4.12.0 proof verified (`Round328.lean` SHA-256 `079d963a761b2ed4bb839ee59e9f513494b9e392e529cf7eb711e9167f99b2cc`, `round328.bin` SHA-256 `225293990c439560b36ea5db7f41826d31565fe24433c406b5abca187314de63`, `open328.bin` SHA-256 `c39d34f2a3eaf3433111b5326fe82e01985162b1f0814a674bb9ebe451642ce4`, `round328heads.bin` SHA-256 `84cb039ee12dca006fb25d5f94665ca5c0e438513274840162a14addb542f997`, independent 2-run exit code 0). Parent inputs match R327 published state (`pending327.tsv` `9ac4572c08720ca28579edcca489f58cab97ba00cd4efab777aec87197504712`, `open327.bin` `401861e2ca02ffedfe0ffee65d5a58519200a57c2ceba94b670b23f874e3c6ba`, `round327.bin` `99c2feb7c573b15a19134684477e12e173f45ac3e4ac6cf759ef294d5f90d0e8`). Round 328 confirms **1,071** citations -- the sixth consecutive round of 1,000 or more (R323 1,000 / R324 1,065 / R325 1,083 / R326 1,111 / R327 1,033): a **4-wave union** of the third-pass `w317_rewave43_batch_plan.json` series W317..W359 [43 waves, 11,380 citations] -- **W343** (269/7), **W344** (259/7), **W345** (270/7), **W346** (273/4) -- 46 source laws (citations by source kind: 府省令 302, 政令 159, 法律 595, 規則 15) -> 123 union pinned current revisions (all `sources.sqlite` matched=1; the R321 EC#10 exemption is not used); 1,096 citations (T1 0 / T2 1,096), all MainProvision; upstream audits 0915 85, 0950 326, 1025 503, 1135 182. It integrates **1,071** unconditional primary-source confirmed citations (395 same-law + 676 cross-law; reducing remaining unconfirmed to **119,388**, below 120,000 for the first time) from 46 formal designs (`design3265.md`..`design3310.md`, 0 audit-only designs; 46 adopting source laws -> 113 adopted destination laws): 478 `p3r_dou`, 395 `p3r_self`, 128 `p3r_title`, 70 `p3r_abbrev`. All 1,071 are Tier 2 rows (1,071 of 1,096) confirmed by the unchanged **R319 T2 channel stage** (stage code byte-identical to R319..R327; the T2 port manifest is the R327 manifest + the 25-law W343-W346 revision extension; the W343 [31] / W344 [19] / W345 [27] / W346 [33] title pins already existed): each track independently re-derives the chain head with its own port resolver, requires the sealed EC#1..#117 guard stack + EC#118 to be clean on its own XML/body/position, releases the module codes only then, and re-runs every downstream native guard on the port-derived chain (port families of the 1,071: DOU 478 / SELF 395 / TITLE 128 / ABBREV 70). Strictly held: **25** rows -- EC#76 **14** (`ec76_conj_chain_upper_narabini_switch` 7: `005221`, `107531`, `107569`, `107619`, `395445`, `395451`, `759540`; `ec76_conj_chain_ext_law_paren` 7: `856519`..`856526` [畜舎等の建築等及び利用の特例に関する法律施行規則第八十六条, 建築基準法 parenthesis inside the chain]; post-release phase-3 on the port chain), EC#118 `ec118_self_scope_head_external_law` **6** (the 6 `0025` `fg8_12_34_advisory` / `2100 TRUE_CATCH` = `1350` `m3c 17` rows, whose upstream self-law reading is wrong on the primary XML: `628032` [食品安全基本法第二十四条 -> 食鳥処理の事業の規制及び食鳥検査に関する法律] and `667466`..`667470` [刑事収容施設及び被収容者等の処遇に関する法律第二百八十六条 -> 更生保護法]; T2 port quarantines), EC#110b `ec110b_comma_only_bare_subunit_upper_level_item` **2** (`396032`, `591021`; T2 port quarantine), `port_head_law_token_unresolved` **2** (`111041`, `111042` 電波法施行規則第五十一条の九の三の二; T2 port quarantine) and `target_unit_missing` **1** (番号法第十九条第八号利用特定個人情報提供命令第百五十二条 `879048`: 「第三条ただし書」 points at 本則第3条 of `421AC1000000037`, which has no ただし書; route `t2_release_target_unit_fail`, accepted only by explicit ID) -- exactly as the W343-W346 prep predicted (the R321 EC#29 hold-direction rule fired 0 times; no t1_port_veto, no native_hold). All 25 stay in pending328 with resolution=null. Both tracks reproduce the prep ledger 1,071/25 exactly (IDs, destinations, families, target SHA-256), the resolution logs, T2 port findings (1,096/1,096) and all 184 outputs are byte-identical to the sealed W343-W346 prep production replica, and the R328 code reproduces the sealed R327 W339-W342 bundle (1,033/20), R326 W335-W338 bundle (1,111/6), R325 W331-W334 bundle (1,083/17), R324 W327-W330 bundle (1,065/11), R323 W323-W326 bundle (1,000/12), R322 W322 bundle (214/3), R321 W321 bundle (275/7), R320 W320 bundle (204/1), R319 W319 bundle (312/1), R318 W318 bundle (155/0), R317 W317 bundle (157/0) and R316 W316 bundle (146/69) byte-for-byte. No catalogue-shared destination title (DUP_TITLE_PINS empty). The Japanese hold-reason map stays at 191 codes (`hold_reason_jp_map_r328.json` = R327 verbatim, KeyError 0). `egov_v2/future_wave_preflight.py` registered 3 new revisions (+6 article probes) and extended 98 existing revisions (+844 article probes) -- 850 probes absent from the pre-patch file (which fails fast on the 3 unregistered revisions) -- raising total registered revisions from 2,210 to **2,213** and preserving all 54 `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 328 preflight (`preflight_ready`, 123 edition pins, 123/123 `common_body_projections` covering all 1,149 W343-W346 articles and equal to the prep isolated patched preflight, 8/8 invalid rejected) passed, and Primary/Independent bundles matched 184/184 files under one-shot `compare_runs.py` (resolution logs byte-identical). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **3265 (`215M10000008036` 健康保険法施行規則 → 3 dst laws)**: accept **16**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **3266 (`324AC0000000183` 協同組合による金融事業に関する法律 → 3 dst laws)**: accept **26**; strictly hold **0** (none).
- **3267 (`325AC0000000239` 商品先物取引法 → 3 dst laws)**: accept **21**; strictly hold **0** (none).
- **3268 (`325CO0000000338` 建築基準法施行令 → 2 dst laws)**: accept **23**; strictly hold **0** (none).
- **3269 (`325M50004000040` 建築基準法施行規則 → 1 dst laws)**: accept **30**; strictly hold **3** (`ec76_conj_chain_upper_narabini_switch` 3).
- **3270 (`325M50080000014` 電波法施行規則 → 6 dst laws)**: accept **15**; strictly hold **2** (`port_head_law_token_unresolved` 2).
- **3271 (`326AC1000000238` 信用金庫法 → 4 dst laws)**: accept **30**; strictly hold **0** (none).
- **3272 (`327AC0000000299` 輸出入取引法 → 3 dst laws)**: accept **31**; strictly hold **0** (none).
- **3273 (`329AC0000000061` 関税法 → 2 dst laws)**: accept **24**; strictly hold **0** (none).
- **3274 (`329M50000100037` 厚生年金保険法施行規則 → 2 dst laws)**: accept **21**; strictly hold **0** (none).
- **3275 (`333M50000040054` 国家公務員共済組合法施行規則 → 3 dst laws)**: accept **24**; strictly hold **0** (none).
- **3276 (`333M50000100053` 国民健康保険法施行規則 → 3 dst laws)**: accept **17**; strictly hold **0** (none).
- **3277 (`334AC0000000123` 実用新案法 → 2 dst laws)**: accept **18**; strictly hold **0** (none).
- **3278 (`334AC0000000125` 意匠法 → 2 dst laws)**: accept **19**; strictly hold **0** (none).
- **3279 (`336M50000400095` 割賦販売法施行規則 → 1 dst laws)**: accept **18**; strictly hold **0** (none).
- **3280 (`337CO0000000135` 国税通則法施行令 → 9 dst laws)**: accept **19**; strictly hold **0** (none).
- **3281 (`339CO0000000383` 宅地建物取引業法施行令 → 4 dst laws)**: accept **28**; strictly hold **0** (none).
- **3282 (`340CO0000000014` 河川法施行令 → 2 dst laws)**: accept **26**; strictly hold **0** (none).
- **3283 (`345AC0000000136` 海洋汚染等及び海上災害の防止に関する法律 → 3 dst laws)**: accept **18**; strictly hold **0** (none).
- **3284 (`350AC0000000028` 作業環境測定法 → 2 dst laws)**: accept **30**; strictly hold **2** (`ec76_conj_chain_upper_narabini_switch` 2).
- **3285 (`350AC0000000067` 大都市地域における住宅及び住宅地の供給の促進に関する特別措置法 → 3 dst laws)**: accept **17**; strictly hold **1** (`ec110b_comma_only_bare_subunit_upper_level_item` 1).
- **3286 (`363CO0000000360` 消費税法施行令 → 8 dst laws)**: accept **29**; strictly hold **0** (none).
- **3287 (`403AC0000000059` 食品等の持続的な供給を実現するための食品等事業者による事業活動の促進及び食品等の取引の適正化に関する法律 → 3 dst laws)**: accept **21**; strictly hold **0** (none).
- **3288 (`406CO0000000413` 不動産特定共同事業法施行令 → 2 dst laws)**: accept **17**; strictly hold **0** (none).
- **3289 (`409AC0000000048` 日本私立学校振興・共済事業団法 → 2 dst laws)**: accept **24**; strictly hold **0** (none).
- **3290 (`409AC0000000049` 密集市街地における防災街区の整備の促進に関する法律 → 7 dst laws)**: accept **22**; strictly hold **0** (none).
- **3291 (`410AC0000000105` 資産の流動化に関する法律 → 6 dst laws)**: accept **30**; strictly hold **0** (none).
- **3292 (`412M50000002129` 投資信託及び投資法人に関する法律施行規則 → 5 dst laws)**: accept **24**; strictly hold **0** (none).
- **3293 (`413AC0000000093` 農林中央金庫法 → 4 dst laws)**: accept **22**; strictly hold **1** (`ec110b_comma_only_bare_subunit_upper_level_item` 1).
- **3294 (`414AC0000000066` 国際受刑者移送法 → 6 dst laws)**: accept **19**; strictly hold **0** (none).
- **3295 (`414AC0000000192` 独立行政法人医薬品医療機器総合機構法 → 2 dst laws)**: accept **23**; strictly hold **0** (none).
- **3296 (`415AC0000000048` 食品安全基本法 → 4 dst laws)**: accept **23**; strictly hold **1** (`ec118_self_scope_head_external_law` 1).
- **3297 (`416AC0000000112` 武力攻撃事態等における国民の保護のための措置に関する法律 → 6 dst laws)**: accept **23**; strictly hold **0** (none).
- **3298 (`417AC0000000050` 刑事収容施設及び被収容者等の処遇に関する法律 → 2 dst laws)**: accept **17**; strictly hold **5** (`ec118_self_scope_head_external_law` 5).
- **3299 (`417AC0000000086` 会社法 → 7 dst laws)**: accept **24**; strictly hold **0** (none).
- **3300 (`417M60000600007` 商品先物取引法に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst laws)**: accept **29**; strictly hold **0** (none).
- **3301 (`419AC1000000051` 日本国憲法の改正手続に関する法律 → 4 dst laws)**: accept **28**; strictly hold **0** (none).
- **3302 (`423AC0000000052` 家事事件手続法 → 4 dst laws)**: accept **29**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **3303 (`423AC0000000117` 東日本大震災からの復興のための施策を実施するために必要な財源の確保に関する特別措置法 → 4 dst laws)**: accept **26**; strictly hold **0** (none).
- **3304 (`424CO0000000115` 福島復興再生特別措置法施行令 → 2 dst laws)**: accept **17**; strictly hold **0** (none).
- **3305 (`426AC0000000011` 地方法人税法 → 3 dst laws)**: accept **30**; strictly hold **0** (none).
- **3306 (`429M60000008079` 地方独立行政法人法別表及び地方独立行政法人法施行令第五条第一項の総務省令で定める事務を定める省令 → 1 dst laws)**: accept **22**; strictly hold **0** (none).
- **3307 (`429M60000200063` 農業保険法施行規則 → 1 dst laws)**: accept **27**; strictly hold **0** (none).
- **3308 (`430M60000100151` 年金生活者支援給付金の支給に関する法律施行規則 → 2 dst laws)**: accept **23**; strictly hold **0** (none).
- **3309 (`503M60000A00006` 畜舎等の建築等及び利用の特例に関する法律施行規則 → 3 dst laws)**: accept **21**; strictly hold **7** (`ec76_conj_chain_ext_law_paren` 7).
- **3310 (`506M60004008009` 行政手続における特定の個人を識別するための番号の利用等に関する法律第十九条第八号に基づく利用特定個人情報の提供に関する命令 → 12 dst laws)**: accept **30**; strictly hold **1** (`target_unit_missing` 1).

## Counts and ledger integrity

- Accepted difference: **1,071** unique IDs (`W328-01`: 2, `W328-02`: 2, `W328-03`: 350, `W328-04`: 295, `W328-05`: 11, `W328-06`: 411; roles: `p3r_abbrev`: 70, `p3r_dou`: 478, `p3r_self`: 395, `p3r_title`: 128; layers: `MainProvision`: 1071).
- Audit-only partitions (0 confirmed / all held): **0**; 46 adopting partitions.
- Strictly held in this round: **25** unique IDs (EC#76 upper_narabini `JP261214-005221`, `107531`, `107569`, `107619`, `395445`, `395451`, `759540`; EC#76 ext_law_paren `JP261214-856519`, `856520`, `856521`, `856522`, `856523`, `856524`, `856526`; EC#118 [0025 advisory: 1350 m3c 17 / T2 port quarantine] `JP261214-628032`, `667466`, `667467`, `667468`, `667469`, `667470`; EC#110b `JP261214-396032`, `591021`; port_head_law_token_unresolved `JP261214-111041`, `111042`; target_unit_missing [t2_release_target_unit_fail] `JP261214-879048`; 7 `ec76_conj_chain_ext_law_paren`, 7 `ec76_conj_chain_upper_narabini_switch`, 6 `ec118_self_scope_head_external_law`, 2 `ec110b_comma_only_bare_subunit_upper_level_item`, 2 `port_head_law_token_unresolved`, 1 `target_unit_missing`). No guesses, exclusions, or reclassifications.
- `pending328.tsv` / `open328.bin`: **119,388** (`pending327` 120,459 minus 1,071).
- `round328.bin`: **168,781** rows (`存在` 159,364 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 123 union pinned current editions (46 source laws + the other destination laws) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 123; no EC#10 exemption used). Audit-only partitions: 0. The negative mutation audit rejected all 8 synthetic mutations (same-title gate exercised synthetically; DUP_TITLE_PINS empty). Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round328.lean` (`17,377,938` B) twice, independently, with exit code 0 (`Run 1: 3.3167s`, `Run 2: 3.2093s`).
