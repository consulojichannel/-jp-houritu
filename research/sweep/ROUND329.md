# Round 329 formal integration

[前次の未確定スナップショット](../../data/open328.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/round329.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/open329.bin)

Formal Lean 4.12.0 proof verified (`Round329.lean` SHA-256 `61135b56d4374240aaf3a0b538e9d7b3558d1f8b9a49554ffd42b2c4d92c1b5a`, `round329.bin` SHA-256 `a6c622719c4085f18f26afc0feacd6db115417523db4a1394e266653f74f1a44`, `open329.bin` SHA-256 `49be72e10eec08033639682ba9e3a5782beee877056d139ce3272451b14d78f3`, `round329heads.bin` SHA-256 `db6ee187be9e63bfb343142baa83f9c00b07e2b9f80d28a1b76b63f9288c8fe7`, independent 2-run exit code 0). Parent inputs match R328 published state (`pending328.tsv` `bca4eccdf50e7f4822584d588d7f8e9f073090c202adaad42a3f7048082b741d`, `open328.bin` `c39d34f2a3eaf3433111b5326fe82e01985162b1f0814a674bb9ebe451642ce4`, `round328.bin` `225293990c439560b36ea5db7f41826d31565fe24433c406b5abca187314de63`). Round 329 confirms **1,094** citations -- the seventh consecutive round of 1,000 or more (R323 1,000 / R324 1,065 / R325 1,083 / R326 1,111 / R327 1,033 / R328 1,071): a **4-wave union** of the third-pass `w317_rewave43_batch_plan.json` series W317..W359 [43 waves, 11,380 citations] -- **W347** (275/0), **W348** (276/1), **W349** (270/2), **W350** (273/2) -- 102 source laws (citations by source kind: 府省令 422, 政令 106, 法律 535, 規則 31) -> 202 union pinned current revisions (all `sources.sqlite` matched=1; the R321 EC#10 exemption is not used); 1,099 citations (T1 0 / T2 1,099), all MainProvision; upstream audits 0915 33, 0950 451, 1025 312, 1135 303. It integrates **1,094** unconditional primary-source confirmed citations (522 same-law + 572 cross-law; reducing remaining unconfirmed to **118,294**, below 119,000 for the first time) from 102 formal designs (`design3311.md`..`design3412.md`, 0 audit-only designs; 102 adopting source laws -> 181 adopted destination laws): 519 `p3r_self`, 280 `p3r_dou`, 209 `p3r_title`, 83 `p3r_abbrev`, 3 `p3r_self_explicit`. All 1,094 are Tier 2 rows (1,094 of 1,099) confirmed by the unchanged **R319 T2 channel stage** (stage code byte-identical to R319..R328; the T2 port manifest is the R328 manifest + the 83-law W347-W350 revision extension; the W347 [29] / W348 [43] / W349 [35] / W350 [36] title pins already existed): each track independently re-derives the chain head with its own port resolver, requires the sealed EC#1..#117 guard stack + EC#118 to be clean on its own XML/body/position, releases the module codes only then, and re-runs every downstream native guard on the port-derived chain (port families of the 1,094: SELF 519 / DOU 280 / TITLE 209 / ABBREV 83 / SELF_EXPLICIT 3). Strictly held: **5** rows -- `mch_attach_token_not_found_in_line` **3** (`234110` 銃砲刀剣類所持等取締法施行令第十五条, `251602` へき地教育振興法施行規則第一条, `788493` 海賊多発海域における日本船舶の警備に関する特別措置法施行令第四条; LAWNUM port family, T2 port quarantines) and EC#76 `ec76_conj_chain_upper_narabini_switch` **2** (`362632` 勤労者財産形成促進法施行令第二十七条の十五, `626304` 土壌汚染対策法施行規則第七十七条; post-release phase-3 on the port chain) -- exactly as the W347-W350 prep predicted (the R321 EC#29 hold-direction rule fired 0 times; no t2_release_target_unit_fail, no t1_port_veto, no native_hold). All 5 stay in pending329 with resolution=null. Both tracks reproduce the prep ledger 1,094/5 exactly (IDs, destinations, families, target SHA-256), the resolution logs, T2 port findings (1,099/1,099) and all 408 outputs are byte-identical to the sealed W347-W350 prep production replica, and the R329 code reproduces the sealed R328 W343-W346 bundle (1,071/25), R327 W339-W342 bundle (1,033/20), R326 W335-W338 bundle (1,111/6), R325 W331-W334 bundle (1,083/17), R324 W327-W330 bundle (1,065/11), R323 W323-W326 bundle (1,000/12), R322 W322 bundle (214/3), R321 W321 bundle (275/7), R320 W320 bundle (204/1), R319 W319 bundle (312/1), R318 W318 bundle (155/0), R317 W317 bundle (157/0) and R316 W316 bundle (146/69) byte-for-byte. No catalogue-shared destination title (DUP_TITLE_PINS empty). The Japanese hold-reason map stays at 191 codes (`hold_reason_jp_map_r329.json` = R328 verbatim, KeyError 0). `egov_v2/future_wave_preflight.py` registered 23 new revisions (+143 article probes) and extended 146 existing revisions (+795 article probes) -- 938 probes absent from the pre-patch file (which fails fast on the 23 unregistered revisions) -- raising total registered revisions from 2,213 to **2,236** and preserving all 54 `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 329 preflight (`preflight_ready`, 202 edition pins, 202/202 `common_body_projections` covering all 1,270 W347-W350 articles and equal to the prep isolated patched preflight, 8/8 invalid rejected) passed, and Primary/Independent bundles matched 408/408 files under one-shot `compare_runs.py` (resolution logs byte-identical). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **3311 (`315M10000100005` 船員保険法施行規則 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3312 (`318AC0000000043` 金融機関の信託業務の兼営等に関する法律 → 2 dst laws)**: accept **12**; strictly hold **0** (none).
- **3313 (`321AC0000000039` 金融機関再建整備法 → 3 dst laws)**: accept **13**; strictly hold **0** (none).
- **3314 (`322AC0000000100` 船員法 → 4 dst laws)**: accept **10**; strictly hold **0** (none).
- **3315 (`322AC0000000164` 児童福祉法 → 3 dst laws)**: accept **8**; strictly hold **0** (none).
- **3316 (`323AC0000000103` 公認会計士法 → 3 dst laws)**: accept **14**; strictly hold **0** (none).
- **3317 (`323AC0000000257` 行政執行法人の労働関係に関する法律 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **3318 (`323M40000800032` 船員職業安定法施行規則 → 3 dst laws)**: accept **13**; strictly hold **0** (none).
- **3319 (`325AC0000000218` 港湾法 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3320 (`325M50080000015` 無線局免許手続規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3321 (`326M50000800091` 船舶職員及び小型船舶操縦者法施行規則 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3322 (`327AC0000000187` 長期信用銀行法 → 3 dst laws)**: accept **10**; strictly hold **0** (none).
- **3323 (`327AC1000000180` 道路法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3324 (`328AC0000000007` 酒税の保全及び酒類業組合等に関する法律 → 3 dst laws)**: accept **9**; strictly hold **0** (none).
- **3325 (`328AC0100000227` 労働金庫法 → 4 dst laws)**: accept **12**; strictly hold **0** (none).
- **3326 (`329AC1000000154` 輸出水産業の振興に関する法律 → 1 dst laws)**: accept **12**; strictly hold **0** (none).
- **3327 (`330AC0000000097` 自動車損害賠償保障法 → 3 dst laws)**: accept **12**; strictly hold **0** (none).
- **3328 (`331AC0000000007` 道路整備特別措置法 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **3329 (`331CO0000000339` 物品管理法施行令 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3330 (`332AC0000000166` 核原料物質、核燃料物質及び原子炉の規制に関する法律 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **3331 (`332AC0000000167` 放射性同位元素等の規制に関する法律 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **3332 (`332M50000800030` 危険物船舶運送及び貯蔵規則 → 4 dst laws)**: accept **8**; strictly hold **0** (none).
- **3333 (`333AC0000000106` 企業担保法 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **3334 (`333AC0000000192` 国民健康保険法 → 3 dst laws)**: accept **10**; strictly hold **0** (none).
- **3335 (`333CO0000000033` 銃砲刀剣類所持等取締法施行令 → 4 dst laws)**: accept **10**; strictly hold **1** (`mch_attach_token_not_found_in_line` 1).
- **3336 (`334M50000002055` 危険物の規制に関する規則 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **3337 (`334M50000080021` へき地教育振興法施行規則 → 2 dst laws)**: accept **10**; strictly hold **1** (`mch_attach_token_not_found_in_line` 1).
- **3338 (`334M50002000023` 中小企業退職金共済法施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3339 (`335AC0000000084` 住宅地区改良法 → 3 dst laws)**: accept **8**; strictly hold **0** (none).
- **3340 (`335AC0000000145` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律 → 3 dst laws)**: accept **10**; strictly hold **0** (none).
- **3341 (`335CO0000000259` 放射性同位元素等の規制に関する法律施行令 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3342 (`335M50000400035` 意匠登録令施行規則 → 1 dst laws)**: accept **11**; strictly hold **0** (none).
- **3343 (`335M50000400036` 商標登録令施行規則 → 2 dst laws)**: accept **12**; strictly hold **0** (none).
- **3344 (`336AC0000000081` 技術研究組合法 → 3 dst laws)**: accept **17**; strictly hold **0** (none).
- **3345 (`336M50000008006` 消防法施行規則 → 2 dst laws)**: accept **16**; strictly hold **0** (none).
- **3346 (`337AC0000000152` 地方公務員等共済組合法 → 4 dst laws)**: accept **13**; strictly hold **0** (none).
- **3347 (`337M50004000003` 宅地造成及び特定盛土等規制法施行規則 → 1 dst laws)**: accept **13**; strictly hold **0** (none).
- **3348 (`338AC0000000125` 商業登記法 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3349 (`339AC0000000129` 母子及び父子並びに寡婦福祉法 → 2 dst laws)**: accept **14**; strictly hold **0** (none).
- **3350 (`339AC0000000170` 電気事業法 → 2 dst laws)**: accept **15**; strictly hold **0** (none).
- **3351 (`339M50000010023` 商業登記規則 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **3352 (`340M50004000007` 河川法施行規則 → 3 dst laws)**: accept **16**; strictly hold **0** (none).
- **3353 (`344AC0000000084` 労働保険の保険料の徴収等に関する法律 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **3354 (`344M50002000024` 職業能力開発促進法施行規則 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **3355 (`345M50000400097` ガス事業法施行規則 → 3 dst laws)**: accept **14**; strictly hold **0** (none).
- **3356 (`345M50000800007` 自動車登録規則 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **3357 (`346CO0000000332` 勤労者財産形成促進法施行令 → 1 dst laws)**: accept **7**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **3358 (`346M50002000027` 勤労者財産形成促進法施行規則 → 1 dst laws)**: accept **12**; strictly hold **0** (none).
- **3359 (`347AC0000000113` 雇用の分野における男女の均等な機会及び待遇の確保等に関する法律 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **3360 (`349M50000400040` 経済産業省関係化学物質の審査及び製造等の規制に関する法律施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3361 (`350M50002000003` 雇用保険法施行規則 → 3 dst laws)**: accept **11**; strictly hold **0** (none).
- **3362 (`351M50000008017` 石油コンビナート等における特定防災施設等及び防災組織等に関する省令 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **3363 (`351M50000040028` 連結財務諸表の用語、様式及び作成方法に関する規則 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **3364 (`354CO0000000267` エネルギーの使用の合理化及び非化石エネルギーへの転換等に関する法律施行令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **3365 (`357M50000040010` 銀行法施行規則 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **3366 (`360M50400000001` 風俗営業等の規制及び業務の適正化等に関する法律施行規則 → 3 dst laws)**: accept **15**; strictly hold **0** (none).
- **3367 (`363AC0000000108` 消費税法 → 3 dst laws)**: accept **9**; strictly hold **0** (none).
- **3368 (`401AC0000000091` 民事保全法 → 2 dst laws)**: accept **15**; strictly hold **0** (none).
- **3369 (`403AC0000000076` 育児休業、介護休業等育児又は家族介護を行う労働者の福祉に関する法律 → 4 dst laws)**: accept **14**; strictly hold **0** (none).
- **3370 (`403M50000040031` 地価税法施行規則 → 4 dst laws)**: accept **9**; strictly hold **0** (none).
- **3371 (`404AC0000000070` 自動車から排出される窒素酸化物及び粒子状物質の特定地域における総量の削減等に関する特別措置法 → 2 dst laws)**: accept **13**; strictly hold **0** (none).
- **3372 (`405M50000240002` 漁業協同組合等の信用事業等に関する命令 → 3 dst laws)**: accept **9**; strictly hold **0** (none).
- **3373 (`406AC1000000106` 政党交付金の交付を受ける政党等に対する法人格の付与に関する法律 → 4 dst laws)**: accept **9**; strictly hold **0** (none).
- **3374 (`407M50000400077` 電気事業法施行規則 → 2 dst laws)**: accept **9**; strictly hold **0** (none).
- **3375 (`407M50400000010` 古物営業法施行規則 → 3 dst laws)**: accept **8**; strictly hold **0** (none).
- **3376 (`410AC0000000114` 感染症の予防及び感染症の患者に対する医療に関する法律 → 1 dst laws)**: accept **13**; strictly hold **0** (none).
- **3377 (`410M50000100099` 感染症の予防及び感染症の患者に対する医療に関する法律施行規則 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3378 (`411AC0000000136` 組織的な犯罪の処罰及び犯罪収益の規制等に関する法律 → 6 dst laws)**: accept **11**; strictly hold **0** (none).
- **3379 (`411M50004000013` 建築基準法に基づく指定建築基準適合判定資格者検定機関等に関する省令 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3380 (`412AC0000000049` 弁理士法 → 6 dst laws)**: accept **11**; strictly hold **0** (none).
- **3381 (`412AC1000000082` 児童虐待の防止等に関する法律 → 3 dst laws)**: accept **10**; strictly hold **0** (none).
- **3382 (`412M50000400192` 中小企業診断士の登録等及び試験に関する規則 → 1 dst laws)**: accept **11**; strictly hold **0** (none).
- **3383 (`414M60000012005` 社債、株式等の振替に関する命令 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **3384 (`414M60001000029` 土壌汚染対策法施行規則 → 1 dst laws)**: accept **8**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **3385 (`415CO0000000329` 独立行政法人水資源機構法施行令 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3386 (`415CO0000000546` 法科大学院への裁判官及び検察官その他の一般職の国家公務員の派遣に関する法律施行令 → 3 dst laws)**: accept **13**; strictly hold **0** (none).
- **3387 (`416AC0000000154` 信託業法 → 3 dst laws)**: accept **8**; strictly hold **0** (none).
- **3388 (`418AC0000000048` 一般社団法人及び一般財団法人に関する法律 → 5 dst laws)**: accept **16**; strictly hold **0** (none).
- **3389 (`418AC0000000108` 信託法 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3390 (`418M60000002047` 投資法人の計算に関する規則 → 3 dst laws)**: accept **9**; strictly hold **0** (none).
- **3391 (`418M60000100019` 障害者の日常生活及び社会生活を総合的に支援するための法律施行規則 → 1 dst laws)**: accept **13**; strictly hold **0** (none).
- **3392 (`419AC0000000023` 特別会計に関する法律 → 6 dst laws)**: accept **12**; strictly hold **0** (none).
- **3393 (`419AC0000000085` 株式会社日本政策投資銀行法 → 2 dst laws)**: accept **10**; strictly hold **0** (none).
- **3394 (`419AC1000000112` 住宅確保要配慮者に対する賃貸住宅の供給の促進に関する法律 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3395 (`419M60000100129` 高齢者の医療の確保に関する法律施行規則 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3396 (`420M60000010048` 一般社団法人等登記規則 → 1 dst laws)**: accept **14**; strictly hold **0** (none).
- **3397 (`421M60001FC8001` 技術研究組合法に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **3398 (`422CO0000000067` 租税特別措置の適用状況の透明化等に関する法律施行令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **3399 (`423AC0000000051` 非訟事件手続法 → 1 dst laws)**: accept **16**; strictly hold **0** (none).
- **3400 (`423AC0000000081` 総合特別区域法 → 1 dst laws)**: accept **12**; strictly hold **0** (none).
- **3401 (`425CO0000000042` 大都市地域における特別区の設置に関する法律施行令 → 1 dst laws)**: accept **10**; strictly hold **0** (none).
- **3402 (`425CO0000000326` 海賊多発海域における日本船舶の警備に関する特別措置法施行令 → 2 dst laws)**: accept **9**; strictly hold **1** (`mch_attach_token_not_found_in_line` 1).
- **3403 (`427AC0000000053` 建築物のエネルギー消費性能の向上等に関する法律 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3404 (`429CO0000000263` 農業保険法施行令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **3405 (`430AC0000000080` 特定複合観光施設区域整備法 → 2 dst laws)**: accept **12**; strictly hold **0** (none).
- **3406 (`430AC0000000101` 地方公共団体の議会の議員及び長の任期満了による選挙等の期日等の臨時特例に関する法律 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **3407 (`503AC1000000019` 過疎地域の持続的発展の支援に関する特別措置法 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **3408 (`503M60000002035` 金融サービス仲介業者等に関する内閣府令 → 6 dst laws)**: accept **10**; strictly hold **0** (none).
- **3409 (`503M60000800068` 国土交通省の所管する法律の規定に基づく立入検査等の際に携帯する職員の身分を示す証明書の様式に関する省令 → 10 dst laws)**: accept **12**; strictly hold **0** (none).
- **3410 (`504M60000240003` 日本農林規格等に関する法律施行規則 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **3411 (`505M60000002049` 為替取引分析業者に関する内閣府令 → 4 dst laws)**: accept **8**; strictly hold **0** (none).
- **3412 (`505M60000042003` 為替取引分析業者に関する命令 → 4 dst laws)**: accept **8**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,094** unique IDs (`W329-01`: 1, `W329-02`: 8, `W329-03`: 412, `W329-04`: 352, `W329-05`: 18, `W329-06`: 303; roles: `p3r_abbrev`: 83, `p3r_dou`: 280, `p3r_self`: 519, `p3r_self_explicit`: 3, `p3r_title`: 209; layers: `MainProvision`: 1094).
- Audit-only partitions (0 confirmed / all held): **0**; 102 adopting partitions.
- Strictly held in this round: **5** unique IDs (mch_attach_token_not_found_in_line [T2 port quarantine] `JP261214-234110`, `251602`, `788493`; EC#76 upper_narabini [post-release phase-3] `JP261214-362632`, `626304`; 3 `mch_attach_token_not_found_in_line`, 2 `ec76_conj_chain_upper_narabini_switch`). No guesses, exclusions, or reclassifications.
- `pending329.tsv` / `open329.bin`: **118,294** (`pending328` 119,388 minus 1,094).
- `round329.bin`: **169,875** rows (`存在` 160,458 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 202 union pinned current editions (102 source laws + the other destination laws) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all 202; no EC#10 exemption used). Audit-only partitions: 0. The negative mutation audit rejected all 8 synthetic mutations (same-title gate exercised synthetically; DUP_TITLE_PINS empty). Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round329.lean` (`17,500,807` B) twice, independently, with exit code 0 (`Run 1: 3.5058s`, `Run 2: 3.4719s`).
