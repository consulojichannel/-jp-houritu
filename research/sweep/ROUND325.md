# Round 325 formal integration

[前次の未確定スナップショット](../../data/open324.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/a59b492d155182f842ce24dfa3bb7a54aeeb4808/data/round325.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/a59b492d155182f842ce24dfa3bb7a54aeeb4808/data/open325.bin)

Formal Lean 4.12.0 proof verified (`Round325.lean` SHA-256 `a4d0032a0603e7684e64b6df0cabe250597df7459589236c0cea4d6821008d9f`, `round325.bin` SHA-256 `615d0e34763f812e24de01763fe730782488e03d391bbdec2604b76e58a65c0a`, `open325.bin` SHA-256 `1823a508bc9b4d93859613ac9982652d35f1eeedf30eb398c554fe420949129a`, `round325heads.bin` SHA-256 `fa9210b11cf4f35a323a37adced4da8a1f8addcd7cbb6c4231295dc14decd60d`, independent 2-run exit code 0). Parent inputs match R324 published state (`pending324.tsv` `d2aaf303d9330453d6c218b05db4ed2fc085a1a7091a2befa3bc275491bd7cb3`, `open324.bin` `a5c5ffef9a74c145d00e4f945b26ca0903c069fc3e2960668736c11cbcae9235`, `round324.bin` `8823e33850a7036bb83b3661d33e724451880bb24d503ec313769d8d483c8c5e`). Round 325 confirms **1,083** citations, the largest single round so far (R324: 1,065): a **4-wave union** of the third-pass `w317_rewave43_batch_plan.json` series W317..W359 [43 waves, 11,380 citations] -- **W331** (271/2), **W332** (276/4), **W333** (276/1), **W334** (260/10) -- 61 source laws (citations by source kind: 府省令 251, 政令 110, 法律 722) -> 155 union pinned current revisions (all `sources.sqlite` matched=1; the R321 EC#10 exemption is not used); 1,100 citations (T1 251 / T2 849), all MainProvision; upstream audits 0915 327, 0950 340, 1025 325, 1135 108. It integrates **1,083** unconditional primary-source confirmed citations (574 same-law + 509 cross-law; reducing remaining unconfirmed to **122,603**, below 123,000 for the first time) from 61 formal designs (`design2902.md`..`design2962.md`, 0 audit-only designs; 61 adopting source laws -> 152 adopted destination laws): 450 `p3r_self`, 297 `p3r_dou`, 117 `self_prose`, 71 `ch6_pinned_official_title_conj`, 47 `p3r_title`, 34 `p3r_abbrev`, 32 `ch5_ctx_def_abbrev`, 14 `ch2_conj_chain_explicit`, 7 `ch3b_same_sent_pinned_title_douhou`, 6 `p3r_self_explicit`, 5 `ch3b_same_sent_pinned_title_douhou_conj`, 2 `ch3_same_sent_douhou`, 1 `table_self_col0`. Tier 1 rows (249 of 251, no upstream module proof) are confirmed by the native production channels AND-gated by the port proof; Tier 2 rows (834 of 849) are confirmed by the unchanged **R319 T2 channel stage** (stage code byte-identical to R319..R324; the T2 port manifest is the R324 manifest + the 75-law W331-W334 revision extension; the W331 [29] / W332 [29] / W333 [38] / W334 [37] title pins already existed): each track independently re-derives the chain head with its own port resolver, requires the sealed EC#1..#117 guard stack + EC#118 to be clean on its own XML/body/position, releases the module codes only then, and re-runs every downstream native guard on the port-derived chain (port families of the 1,083: SELF 568 / DOU 311 / TITLE 132 / ABBREV 66 / SELF_EXPLICIT 6 [debut: explicit 本法/この法律 chain heads]). Strictly held: **17** rows -- EC#118 `ec118_self_scope_head_external_law` **7** (the `2100` Phase 5A `TRUE_CATCH` rows of 船員職業安定法第九十二条 `038977`/`038978`/`038979`/`038980`/`038988` [upstream self-law, but the primary XML enumeration chain is headed by 同法 = 船員法 across 「第七章、」 and a parenthesised 「（第五項を除く。）」; closed by the **R325 EC#118b** hold-direction extension (depth-0 period split + 編/章/節/款/目 units, EC#118 chain peel only) in both tracks] and 雇用保険法第七十二条 `392631`/`392651` [R324 EC#118]), EC#76 `ec76_conj_chain_upper_narabini_switch` **6** (電波法第三十八条の三十一 `071838`, 道路法施行令第二十六条 `142538`/`142540`/`142542`/`142544`, 中小企業等経営強化法第七十三条 `557765`; post-release phase-3 on the port chain), EC#110a **2** (中小企業退職金共済法第三十一条の三 `247560` [T2 port quarantine], 船舶消防設備規則第六十四条 `325215` [T1 port veto]) and EC#110b **2** (刑事訴訟法第五百十三条 `040498` [T2 port quarantine], 食品循環資源の再生利用等の促進に関する法律第二十五条 `571900` [T1 port veto]) -- exactly as the W331-W334 prep predicted (the R321 EC#29 hold-direction rule fired 0 times). All 17 stay in pending325 with resolution=null. Both tracks reproduce the prep ledger 1,083/17 exactly (IDs, destinations, families, target SHA-256), the resolution logs, T2 port findings (1,100/1,100) and all 244 outputs are byte-identical to the sealed W331-W334 prep production replica, and the R325 code reproduces the sealed R324 W327-W330 bundle (1,065/11), R323 W323-W326 bundle (1,000/12), R322 W322 bundle (214/3), R321 W321 bundle (275/7), R320 W320 bundle (204/1), R319 W319 bundle (312/1), R318 W318 bundle (155/0), R317 W317 bundle (157/0) and R316 W316 bundle (146/69) byte-for-byte. No catalogue-shared destination title (DUP_TITLE_PINS empty). The Japanese hold-reason map stays at 191 codes (`hold_reason_jp_map_r325.json` = R324 verbatim, KeyError 0). `egov_v2/future_wave_preflight.py` registered 9 new revisions (+48 article probes) and extended 120 existing revisions (+842 article probes) -- 890 probes absent from the pre-patch file (which fails fast on the 9 unregistered revisions) -- raising total registered revisions from 2,109 to **2,118** and preserving all 54 `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 325 preflight (`preflight_ready`, 155 edition pins, 155/155 `common_body_projections` covering all 1,179 W331-W334 articles and equal to the prep isolated patched preflight, 8/8 invalid rejected) passed, and Primary/Independent bundles matched 244/244 files under one-shot `compare_runs.py` (resolution logs byte-identical). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **2902 (`314AC0000000073` 船員保険法 → 3 dst laws)**: accept **20**; strictly hold **0** (none).
- **2903 (`323AC0000000130` 船員職業安定法 → 5 dst laws)**: accept **10**; strictly hold **5** (`ec118_self_scope_head_external_law` 5).
- **2904 (`323AC0000000131` 刑事訴訟法 → 1 dst laws)**: accept **22**; strictly hold **1** (`ec110b_comma_only_bare_subunit_upper_level_item` 1).
- **2905 (`323AC0000000200` 消費生活協同組合法 → 4 dst laws)**: accept **22**; strictly hold **0** (none).
- **2906 (`323AC1000000194` 政治資金規正法 → 2 dst laws)**: accept **15**; strictly hold **0** (none).
- **2907 (`324AC0000000195` 土地改良法 → 3 dst laws)**: accept **19**; strictly hold **0** (none).
- **2908 (`324AC0000000270` 私立学校法 → 3 dst laws)**: accept **15**; strictly hold **0** (none).
- **2909 (`325AC0000000131` 電波法 → 2 dst laws)**: accept **21**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2910 (`327AC0000000231` 航空法 → 1 dst laws)**: accept **19**; strictly hold **0** (none).
- **2911 (`327AC1000000176` 宅地建物取引業法 → 4 dst laws)**: accept **13**; strictly hold **0** (none).
- **2912 (`327CO0000000368` 防衛省の職員の給与等に関する法律施行令 → 3 dst laws)**: accept **16**; strictly hold **0** (none).
- **2913 (`327CO0000000479` 道路法施行令 → 2 dst laws)**: accept **9**; strictly hold **4** (`ec76_conj_chain_upper_narabini_switch` 4).
- **2914 (`327M50000800056` 航空法施行規則 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **2915 (`328M50000080028` 私立学校教職員共済法施行規則 → 4 dst laws)**: accept **21**; strictly hold **0** (none).
- **2916 (`329CO0000000110` 厚生年金保険法施行令 → 2 dst laws)**: accept **17**; strictly hold **0** (none).
- **2917 (`334AC0000000121` 特許法 → 3 dst laws)**: accept **25**; strictly hold **0** (none).
- **2918 (`334AC0000000160` 中小企業退職金共済法 → 1 dst laws)**: accept **16**; strictly hold **1** (`ec110a_bare_subunit_nonascending_self_article_switch` 1).
- **2919 (`337AC0000000150` 激甚災害に対処するための特別の財政援助等に関する法律 → 5 dst laws)**: accept **13**; strictly hold **0** (none).
- **2920 (`337M5000008A001` 地方公務員等共済組合法施行規程 → 4 dst laws)**: accept **20**; strictly hold **0** (none).
- **2921 (`340AC0000000034` 法人税法 → 7 dst laws)**: accept **17**; strictly hold **0** (none).
- **2922 (`340M50000800037` 船舶消防設備規則 → 1 dst laws)**: accept **18**; strictly hold **1** (`ec110a_bare_subunit_nonascending_self_article_switch` 1).
- **2923 (`344AC0000000038` 都市再開発法 → 2 dst laws)**: accept **23**; strictly hold **0** (none).
- **2924 (`345AC0000000137` 廃棄物の処理及び清掃に関する法律 → 2 dst laws)**: accept **24**; strictly hold **0** (none).
- **2925 (`349AC0000000116` 雇用保険法 → 3 dst laws)**: accept **18**; strictly hold **2** (`ec118_self_scope_head_external_law` 2).
- **2926 (`351CO0000000129` 石油コンビナート等災害防止法施行令 → 3 dst laws)**: accept **14**; strictly hold **0** (none).
- **2927 (`353M50000400034` 特許協力条約に基づく国際出願等に関する法律施行規則 → 1 dst laws)**: accept **17**; strictly hold **0** (none).
- **2928 (`354AC0000000051` 林業経営基盤の強化等の促進のための資金の融通等に関する暫定措置法 → 3 dst laws)**: accept **18**; strictly hold **0** (none).
- **2929 (`355AC0000000065` 農業経営基盤強化促進法 → 6 dst laws)**: accept **21**; strictly hold **0** (none).
- **2930 (`357AC0000000080` 高齢者の医療の確保に関する法律 → 5 dst laws)**: accept **16**; strictly hold **0** (none).
- **2931 (`359AC0000000061` 湖沼水質保全特別措置法 → 3 dst laws)**: accept **14**; strictly hold **0** (none).
- **2932 (`360M50001000030` 事業用電気通信設備規則 → 2 dst laws)**: accept **15**; strictly hold **0** (none).
- **2933 (`361M50002000020` 労働者派遣事業の適正な運営の確保及び派遣労働者の保護等に関する法律施行規則 → 4 dst laws)**: accept **18**; strictly hold **0** (none).
- **2934 (`409AC0000000081` 環境影響評価法 → 2 dst laws)**: accept **18**; strictly hold **0** (none).
- **2935 (`409AC0000000123` 介護保険法 → 4 dst laws)**: accept **14**; strictly hold **0** (none).
- **2936 (`410AC0000000092` 中心市街地の活性化に関する法律 → 6 dst laws)**: accept **19**; strictly hold **0** (none).
- **2937 (`410M50000040029` 外国為替の取引等の報告に関する省令 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **2938 (`411AC0000000018` 中小企業等経営強化法 → 2 dst laws)**: accept **14**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2939 (`411AC0000000103` 独立行政法人通則法 → 4 dst laws)**: accept **22**; strictly hold **0** (none).
- **2940 (`411AC0000000112` 家畜排せつ物の管理の適正化及び利用の促進に関する法律 → 1 dst laws)**: accept **14**; strictly hold **0** (none).
- **2941 (`411AC0000000225` 民事再生法 → 5 dst laws)**: accept **23**; strictly hold **0** (none).
- **2942 (`411M50000100036` 介護保険法施行規則 → 4 dst laws)**: accept **14**; strictly hold **0** (none).
- **2943 (`412AC0000000116` 食品循環資源の再生利用等の促進に関する法律 → 2 dst laws)**: accept **19**; strictly hold **1** (`ec110b_comma_only_bare_subunit_upper_level_item` 1).
- **2944 (`412CO0000000480` 投資信託及び投資法人に関する法律施行令 → 4 dst laws)**: accept **18**; strictly hold **0** (none).
- **2945 (`414AC0000000078` マンションの再生等の円滑化に関する法律 → 6 dst laws)**: accept **19**; strictly hold **0** (none).
- **2946 (`414AC0000000159` 独立行政法人日本学術振興会法 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **2947 (`414M60000100022` 確定給付企業年金法施行規則 → 1 dst laws)**: accept **19**; strictly hold **0** (none).
- **2948 (`415AC0000000057` 個人情報の保護に関する法律 → 3 dst laws)**: accept **17**; strictly hold **0** (none).
- **2949 (`417AC0000000024` 地域再生法 → 5 dst laws)**: accept **19**; strictly hold **0** (none).
- **2950 (`417M60000010018` 不動産登記規則 → 3 dst laws)**: accept **22**; strictly hold **0** (none).
- **2951 (`417M60000600003` 商品先物取引法施行規則 → 5 dst laws)**: accept **23**; strictly hold **0** (none).
- **2952 (`418M60000100171` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく指定障害福祉サービスの事業等の人員、設備及び運営に関する基準 → 1 dst laws)**: accept **21**; strictly hold **0** (none).
- **2953 (`419AC0000000037` 国際刑事裁判所に対する協力等に関する法律 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **2954 (`419AC0000000088` 更生保護法 → 3 dst laws)**: accept **20**; strictly hold **0** (none).
- **2955 (`421M60000400022` 中小企業における経営の承継の円滑化に関する法律施行規則 → 2 dst laws)**: accept **15**; strictly hold **0** (none).
- **2956 (`422CO0000000135` 日本国憲法の改正手続に関する法律施行令 → 3 dst laws)**: accept **15**; strictly hold **0** (none).
- **2957 (`423AC0000000122` 東日本大震災復興特別区域法 → 8 dst laws)**: accept **16**; strictly hold **0** (none).
- **2958 (`423CO0000000112` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行令 → 7 dst laws)**: accept **21**; strictly hold **0** (none).
- **2959 (`424AC0000000031` 新型インフルエンザ等対策特別措置法 → 4 dst laws)**: accept **21**; strictly hold **0** (none).
- **2960 (`425AC0000000055` 大規模災害からの復興に関する法律 → 7 dst laws)**: accept **15**; strictly hold **0** (none).
- **2961 (`425AC0000000098` 産業競争力強化法 → 6 dst laws)**: accept **23**; strictly hold **0** (none).
- **2962 (`505AC0000000069` 我が国の防衛力の抜本的な強化等のために必要な財源の確保に関する特別措置法 → 5 dst laws)**: accept **20**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,083** unique IDs (`W325-01`: 17, `W325-02`: 1, `W325-03`: 356, `W325-04`: 309, `W325-05`: 31, `W325-06`: 369; roles: `ch2_conj_chain_explicit`: 14, `ch3_same_sent_douhou`: 2, `ch3b_same_sent_pinned_title_douhou`: 7, `ch3b_same_sent_pinned_title_douhou_conj`: 5, `ch5_ctx_def_abbrev`: 32, `ch6_pinned_official_title_conj`: 71, `p3r_abbrev`: 34, `p3r_dou`: 297, `p3r_self`: 450, `p3r_self_explicit`: 6, `p3r_title`: 47, `self_prose`: 117, `table_self_col0`: 1; layers: `MainProvision`: 1083).
- Audit-only partitions (0 confirmed / all held): **0**; 61 adopting partitions.
- Strictly held in this round: **17** unique IDs (EC#118 [2100 TRUE_CATCH / R325 EC#118b] `JP261214-038977`, `038978`, `038979`, `038980`, `038988`; EC#118 [R324] `JP261214-392631`, `392651`; EC#76 `JP261214-071838`, `142538`, `142540`, `142542`, `142544`, `557765`; EC#110a `JP261214-247560`, `325215`; EC#110b `JP261214-040498`, `571900`; 7 `ec118_self_scope_head_external_law`, 6 `ec76_conj_chain_upper_narabini_switch`, 2 `ec110a_bare_subunit_nonascending_self_article_switch`, 2 `ec110b_comma_only_bare_subunit_upper_level_item`). No guesses, exclusions, or reclassifications.
- `pending325.tsv` / `open325.bin`: **122,603** (`pending324` 123,686 minus 1,083).
- `round325.bin`: **165,566** rows (`存在` 156,149 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 155 union pinned current editions (61 source laws + the other destination laws) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 155; no EC#10 exemption used). Audit-only partitions: 0. The negative mutation audit rejected all 8 synthetic mutations (same-title gate exercised synthetically; DUP_TITLE_PINS empty). Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round325.lean` (`17,007,921` B) twice, independently, with exit code 0 (`Run 1: 6.2048s`, `Run 2: 3.4863s`).
