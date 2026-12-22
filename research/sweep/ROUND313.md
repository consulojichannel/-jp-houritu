# Round 313 formal integration

[前次の未確定スナップショット](../../data/open312.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e13018760e085290f074f22832496ab6616a4520/data/round313.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/e13018760e085290f074f22832496ab6616a4520/data/open313.bin)

Formal Lean 4.12.0 proof verified (`Round313.lean` SHA-256 `77d3b67b87473d426815a28550861453a7d16d9c506b084eef28301b281905fa`, `round313.bin` SHA-256 `dfab067b631135bd5f4a65dca596e0c9a584f0e53f89598e26ae657151c0c97e`, `open313.bin` SHA-256 `1e05a82867b1cde4f2e89ab32cdcd44622ac9694f3d12d612652ff34cbc2384f`, `round313heads.bin` SHA-256 `f2c1a1ff6db585fea8c0b2e0895d312302a663c4d2dcfc80cbc1fe119c913f77`, independent 2-run exit code 0). Parent inputs match R312 published state (`pending312.tsv` `9e149e077904e1f60886e3d045359e17d25f989b2e038ab72962342b9f988811`, `open312.bin` `5c42b4df1f7a3a557054693b54b927c4624a693ac472794ed459159c0da8ff0b`, `round312.bin` `7f67a167fd70d4f15f211e2e9ec8ebc8e36aae75b071a1c221776d618dac4ed5`). Wave 313 (`w308_batch_plan.json` W313, the sixth wave of the W308..W316 series; T3B_main_small_law_tail, 84 source laws -> 92 destination laws, 172 union pinned current revisions with 4 intersecting; advisory paren rate 16.55%; 25 table rows) integrates **212** unconditional primary-source confirmed citations (all MainProvision; 3 same-law [1 `self_prose` + 2 `table_self_col0` with the middle-column phrase verbatim in the target article] + 209 cross-law; reducing remaining unconfirmed to **127,651**) across 84 formal designs (`design2118.md`–`design2201.md`, 16 audit-only designs [`2119` 健康保険法施行令 0/4, `2120` 連合国財産である株式の回復に関する政令の施行に関する省令 0/3, `2141` 森林組合法施行令 0/4, `2142` 広域臨海環境整備センター法施行規則 0/4, `2143` 労働金庫法施行令 0/3, `2155` 保険業法施行令 0/3, `2160` 原子力災害対策特別措置法 0/3, `2171` 独立行政法人農業者年金基金法施行規則 0/4, `2174` 地方独立行政法人法施行規則 0/4, `2175` 労働金庫及び労働金庫連合会の金融機能の強化のための特別措置に関する命令 0/3, `2177` 中小企業団体の組織に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 0/4, `2181` 高齢者の医療の確保に関する法律による保険者の前期高齢者交付金等の額の算定等に関する省令 0/4, `2182` 地域公共交通の活性化及び再生に関する法律に基づく道路運送高度化実施計画等の認定に係る都道府県公安委員会の意見の聴取に関する命令 0/4, `2184` 国立研究開発法人森林研究・整備機構が行う特例業務に関する省令 0/4, `2187` 日本年金機構の業務運営に関する省令 0/4, `2198` 存続都道府県中央会等の組織変更の登記に関する政令 0/4] with 0 confirmed and all 59 citations strictly held; 68 adopting source laws -> 78 adopted destination laws): 104 `ch5_ctx_def_abbrev`, 58 `ch6_pinned_official_title_conj`, 27 `ch2_conj_chain_explicit`, 8 `ch3b_same_sent_pinned_title_douhou`, 5 `ch3b_same_sent_pinned_title_douhou_conj`, 4 `ch3_same_sent_douhou_conj`, 2 `ch4_same_sent_inline_abbrev_conj`, 2 `table_self_col0`, 1 `ch3_same_sent_douhou`, 1 `self_prose`. Strictly held 78 citations (24 `enclosing_conditional_paren`, 16 `ec83b_cross_law_table_col0_channel_unverified`, 13 `ec76_conj_chain_upper_narabini_switch`, 5 `trailing_paren_restriction`, 4 `self_table_lead_in_ext_law`, 3 `ec23_table_lead_in_paren_excl`, 3 `ec68_time_frozen_statute`, 3 `ec79_chain_final_junyo_or_cond_paren`, 2 `chain_final_korera_junyo_paren`, 2 `clause_tail_exclusion_paren`, 2 `ec29_self_suffix_collision`, 1 `ec20_abbrev_out_of_hierarchical_scope`) remain `未確定` in `pending313.tsv` and `open313.bin` without guessing or exclusion (Japanese reasons from the 87-code `hold_reason_jp_map_w313.json`, inherited unchanged from W312). Table rows: EC#83b holds all 16 cross-law table col0 rows in both tracks with target law equal to the upstream destination; this includes the EC#61 origin rows 原子力災害対策特別措置法 Art.28 (559904/559908/559909, lead-in 「災害対策基本法の次の表の上欄」), which the R309/R310 detectors did not recognise and which the new symmetric R313 detector (「<pinned official title of another law>の次の表」 → cross-law table, never the self-law path) now routes to 災害対策基本法; self-table rows: 2 confirmed (`table_self_col0`), EC#23 3 and lead-in external law 4 held. W313 has no EC#49..61 advisory; EC#81 / EC#83a / EC#110 fire 0 and EC#112 releases 0. `egov_v2/future_wave_preflight.py` registered 58 new revisions (+113 article probes, +0 new `S:` probes) and extended 70 existing revisions (+130 article probes), bringing total registered revisions from 1,571 to **1,629** while preserving all 35 prior `S:` probes and the full-coverage guard (38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 313 preflight (`preflight_ready`, 172 edition pins, 172/172 `common_body_projections` covering all 343 W313 articles, `fixture-wave313` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 336/336 files under one-shot `compare_runs.py` with full symmetric EC#1..EC#83 + EC#79(c) + EC#110 + EC#112 guards (13 `ec76_conj_chain_upper_narabini_switch`, 3 `ec79_chain_final_junyo_or_cond_paren` Phase-3 first-reason holds). S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **2118 (`138AC0000000054` 工場抵当法 → 2 dst laws)**: accept **1**; strictly hold **2** (`ec29_self_suffix_collision` 2).
- **2119 (`215IO0000000243` 健康保険法施行令 → 1 dst laws)**: accept **0**; strictly hold **4** (`ec83b_cross_law_table_col0_channel_unverified` 4). **[audit-only partition: 0 confirmed / all held]**
- **2120 (`324M50000040085` 連合国財産である株式の回復に関する政令の施行に関する省令 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec68_time_frozen_statute` 3). **[audit-only partition: 0 confirmed / all held]**
- **2121 (`324M50037D82001` 産業標準化法施行規則 → 1 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2122 (`326M50000002049` 特別調達資金会計官及び特別調達資金出納命令官受入事務規程 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2123 (`327AC0000000140` 日本国とアメリカ合衆国との間の相互協力及び安全保障条約第六条に基づく施設及び区域並びに日本国における合衆国軍隊の地位に関する協定の実施に伴う土地等の使用等に関する特別措置法 → 1 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2124 (`327CO0000000368` 防衛省の職員の給与等に関する法律施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2125 (`328CO0000000190` 社会保険審査官及び社会保険審査会法施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2126 (`329AC0000000149` 日本国における国際連合の軍隊の地位に関する協定の実施に伴う所得税法等の臨時特例に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2127 (`330AC0000000104` 地方揮発油税法 → 1 dst laws)**: accept **2**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **2128 (`330CO0000000255` 補助金等に係る予算の執行の適正化に関する法律施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2129 (`332CO0000000057` 揮発油税法施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2130 (`332CO0000000188` 特定多目的ダム法施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2131 (`332M50000002084` 核燃料物質の使用等に関する規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2132 (`336AC0000000195` 踏切道改良促進法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2133 (`336M50004000028` 車両の通行の許可の手続等を定める省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2134 (`340M50000040049` 国税質問検査章規則 → 1 dst laws)**: accept **2**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **2135 (`343M50000040027` 金融機関の合併及び転換の手続等に関する内閣府令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2136 (`346M50000402002` 水質汚濁防止法施行規則 → 1 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2137 (`346M50014D00001` 騒音規制法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2138 (`350M50000002014` 失業者の退職手当支給規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2139 (`351M50000002058` 振動規制法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2140 (`352M50000800033` 放射性同位元素等車両運搬規則 → 1 dst laws)**: accept **3**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **2141 (`353CO0000000286` 森林組合法施行令 → 2 dst laws)**: accept **0**; strictly hold **4** (`ec83b_cross_law_table_col0_channel_unverified` 3, `trailing_paren_restriction` 1). **[audit-only partition: 0 confirmed / all held]**
- **2142 (`356M50000900002` 広域臨海環境整備センター法施行規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`enclosing_conditional_paren` 4). **[audit-only partition: 0 confirmed / all held]**
- **2143 (`357CO0000000046` 労働金庫法施行令 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec83b_cross_law_table_col0_channel_unverified` 3). **[audit-only partition: 0 confirmed / all held]**
- **2144 (`358M50000040040` 貸金業法施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2145 (`358M50400000001` 警備業の要件に関する規則 → 3 dst laws)**: accept **3**; strictly hold **1** (`ec20_abbrev_out_of_hierarchical_scope` 1).
- **2146 (`360M50004000007` 道路整備事業に係る国の財政上の特別措置に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2147 (`401AC0000000058` 特定農地貸付けに関する農地法等の特例に関する法律 → 1 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2148 (`401AC0000000083` 貨物自動車運送事業法 → 2 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2149 (`403M50000040031` 地価税法施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **2150 (`405CO0000000340` 計量法関係手数料令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2151 (`405M50000800003` 国際観光ホテル整備法施行規則 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2152 (`406CO0000000371` 政党助成法施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2153 (`406M50400000001` 届出自動車教習所が行う教習の課程の指定に関する規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2154 (`407CO0000000098` 主要食糧の需給及び価格の安定に関する法律施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2155 (`407CO0000000425` 保険業法施行令 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec83b_cross_law_table_col0_channel_unverified` 3). **[audit-only partition: 0 confirmed / all held]**
- **2156 (`407M50004000002` 被災市街地復興特別措置法施行規則 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2157 (`408M50000040005` 保険業法施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2158 (`408M50000040007` 損害保険料率算出団体に関する内閣府令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2159 (`408M50000400064` 工業所有権の手数料等を現金により納付する場合における手続に関する省令 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2160 (`411AC0000000156` 原子力災害対策特別措置法 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec83b_cross_law_table_col0_channel_unverified` 3). **[audit-only partition: 0 confirmed / all held]**
- **2161 (`411AC0000000224` 国と民間企業との間の人事交流に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2162 (`411M50000002067` ダイオキシン類対策特別措置法施行規則 → 1 dst laws)**: accept **2**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2163 (`412CO0000000173` 自衛隊員倫理規程 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2164 (`412M50000002122` 研究開発段階発電用原子炉の設置、運転等に関する規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2165 (`412M50000002128` 資産の流動化に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2166 (`412M50000002129` 投資信託及び投資法人に関する法律施行規則 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2167 (`412M50004800014` 公共土木施設災害復旧事業費国庫負担法施行規則 → 3 dst laws)**: accept **3**; strictly hold **1** (`trailing_paren_restriction` 1).
- **2168 (`413AC0000000075` 社債、株式等の振替に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2169 (`414AC0000000022` 都市再生特別措置法 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2170 (`414CO0000000389` 使用済自動車の再資源化等に関する法律施行令 → 2 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2171 (`415M60000200095` 独立行政法人農業者年金基金法施行規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`enclosing_conditional_paren` 4). **[audit-only partition: 0 confirmed / all held]**
- **2172 (`416AC0000000121` 判事補及び検事の弁護士職務経験に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2173 (`416CO0000000275` 武力攻撃事態等における国民の保護のための措置に関する法律施行令 → 2 dst laws)**: accept **4**; strictly hold **0** (none).
- **2174 (`416M60000008051` 地方独立行政法人法施行規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`enclosing_conditional_paren` 4). **[audit-only partition: 0 confirmed / all held]**
- **2175 (`416M60000102007` 労働金庫及び労働金庫連合会の金融機能の強化のための特別措置に関する命令 → 1 dst laws)**: accept **0**; strictly hold **3** (`ec23_table_lead_in_paren_excl` 3). **[audit-only partition: 0 confirmed / all held]**
- **2176 (`417M60000600003` 商品先物取引法施行規則 → 2 dst laws)**: accept **3**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2177 (`417M60000F40003` 中小企業団体の組織に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst laws)**: accept **0**; strictly hold **4** (`chain_final_korera_junyo_paren` 2, `trailing_paren_restriction` 2). **[audit-only partition: 0 confirmed / all held]**
- **2178 (`418AC0000000091` 高齢者、障害者等の移動等の円滑化の促進に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2179 (`418M60000010012` 会社法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2180 (`419M60000010028` 一般社団法人及び一般財団法人に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2181 (`419M60000100140` 高齢者の医療の確保に関する法律による保険者の前期高齢者交付金等の額の算定等に関する省令 → 1 dst laws)**: accept **0**; strictly hold **4** (`self_table_lead_in_ext_law` 4). **[audit-only partition: 0 confirmed / all held]**
- **2182 (`419M60000802002` 地域公共交通の活性化及び再生に関する法律に基づく道路運送高度化実施計画等の認定に係る都道府県公安委員会の意見の聴取に関する命令 → 1 dst laws)**: accept **0**; strictly hold **4** (`ec79_chain_final_junyo_or_cond_paren` 3, `trailing_paren_restriction` 1). **[audit-only partition: 0 confirmed / all held]**
- **2183 (`419M60002000010` 地方防衛局組織規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2184 (`420M60000200022` 国立研究開発法人森林研究・整備機構が行う特例業務に関する省令 → 1 dst laws)**: accept **0**; strictly hold **4** (`enclosing_conditional_paren` 4). **[audit-only partition: 0 confirmed / all held]**
- **2185 (`420M60000F5A001` 犯罪による収益の移転防止に関する法律施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **2186 (`421M60000002048` 消費者安全法施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2187 (`421M60000100165` 日本年金機構の業務運営に関する省令 → 1 dst laws)**: accept **0**; strictly hold **4** (`enclosing_conditional_paren` 4). **[audit-only partition: 0 confirmed / all held]**
- **2188 (`422M60000002004` 資金移動業者に関する内閣府令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **2189 (`422M60000012005` 資金移動業履行保証金規則 → 1 dst laws)**: accept **2**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **2190 (`422M60000440002` 株式会社日本政策金融公庫の特定事業促進円滑化業務の実施に関し必要な事項を定める省令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2191 (`423CO0000000257` 原子力損害賠償・廃炉等支援機構法施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2192 (`423M60000008094` 衛星一般放送に関する送信の標準方式 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2193 (`423M60000010044` 日本国との平和条約に基づき日本の国籍を離脱した者等の出入国管理に関する特例法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2194 (`424AC0000000084` 都市の低炭素化の促進に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2195 (`426CO0000000013` 産業競争力強化法施行令 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **2196 (`426CO0000000377` 地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律施行令 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2197 (`427AC0000000053` 建築物のエネルギー消費性能の向上等に関する法律 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2198 (`428CO0000000028` 存続都道府県中央会等の組織変更の登記に関する政令 → 1 dst laws)**: accept **0**; strictly hold **4** (`ec76_conj_chain_upper_narabini_switch` 4). **[audit-only partition: 0 confirmed / all held]**
- **2199 (`428M60000048005` 外国居住者等の所得に対する相互主義による所得税等の非課税等に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **1** (`ec76_conj_chain_upper_narabini_switch` 1).
- **2200 (`430M60000200078` 森林経営管理法施行規則 → 1 dst laws)**: accept **4**; strictly hold **0** (none).
- **2201 (`503M60004000010` 公的給付の支給等の迅速かつ確実な実施のための預貯金口座の登録等に関する法律施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **212** unique IDs (`W313-01`: 2, `W313-03`: 11, `W313-04`: 169, `W313-06`: 30; roles: `ch2_conj_chain_explicit`: 27, `ch3_same_sent_douhou`: 1, `ch3_same_sent_douhou_conj`: 4, `ch3b_same_sent_pinned_title_douhou`: 8, `ch3b_same_sent_pinned_title_douhou_conj`: 5, `ch4_same_sent_inline_abbrev_conj`: 2, `ch5_ctx_def_abbrev`: 104, `ch6_pinned_official_title_conj`: 58, `self_prose`: 1, `table_self_col0`: 2; layers: `MainProvision`: 212).
- Audit-only partitions (0 confirmed / all held): **16** (`2119` 健康保険法施行令 0/4, `2120` 連合国財産である株式の回復に関する政令の施行に関する省令 0/3, `2141` 森林組合法施行令 0/4, `2142` 広域臨海環境整備センター法施行規則 0/4, `2143` 労働金庫法施行令 0/3, `2155` 保険業法施行令 0/3, `2160` 原子力災害対策特別措置法 0/3, `2171` 独立行政法人農業者年金基金法施行規則 0/4, `2174` 地方独立行政法人法施行規則 0/4, `2175` 労働金庫及び労働金庫連合会の金融機能の強化のための特別措置に関する命令 0/3, `2177` 中小企業団体の組織に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 0/4, `2181` 高齢者の医療の確保に関する法律による保険者の前期高齢者交付金等の額の算定等に関する省令 0/4, `2182` 地域公共交通の活性化及び再生に関する法律に基づく道路運送高度化実施計画等の認定に係る都道府県公安委員会の意見の聴取に関する命令 0/4, `2184` 国立研究開発法人森林研究・整備機構が行う特例業務に関する省令 0/4, `2187` 日本年金機構の業務運営に関する省令 0/4, `2198` 存続都道府県中央会等の組織変更の登記に関する政令 0/4); 68 adopting partitions.
- Strictly held in this wave: **78** unique IDs (`chain_final_korera_junyo_paren` 2, `clause_tail_exclusion_paren` 2, `ec20_abbrev_out_of_hierarchical_scope` 1, `ec23_table_lead_in_paren_excl` 3, `ec29_self_suffix_collision` 2, `ec68_time_frozen_statute` 3, `ec76_conj_chain_upper_narabini_switch` 13, `ec79_chain_final_junyo_or_cond_paren` 3, `ec83b_cross_law_table_col0_channel_unverified` 16, `enclosing_conditional_paren` 24, `self_table_lead_in_ext_law` 4, `trailing_paren_restriction` 5), still `未確定` in `open313.bin` and `pending313.tsv`. No guesses, exclusions, or reclassifications.
- `pending313.tsv` / `open313.bin`: **127,651** (`pending312` 127,863 minus 212).
- `round313.bin`: **160,518** rows (`存在` 151,101 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 172 union pinned current editions (84 source + 92 destination laws, 4 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`). Audit-only partitions: 16. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round313.lean` (`16,567,201` B) twice, independently, with exit code 0 (`Run 1: 3.9394s`, `Run 2: 2.9850s`).
