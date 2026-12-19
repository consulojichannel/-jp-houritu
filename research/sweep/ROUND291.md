# Round 291 formal integration

[前次の未確定スナップショット](../../data/open290.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/f5592327eb38d4526f656cd16f8e55af719cfe54/data/round291.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/f5592327eb38d4526f656cd16f8e55af719cfe54/data/open291.bin)

Formal Lean 4.12.0 proof verified (`Round291.lean` SHA-256 `6887271200f3ab009c02ad95022afa9dd66f9a391ee2f0550c8c6f85949481de`, `round291.bin` SHA-256 `ecad41a024858922cc1a77810536b6ed77eae6bf8285f30ba8c348191bb28623`, `open291.bin` SHA-256 `9b2214eb3d113ab54d7cb5116cda7d3cf382d00b4398fb693030b5fe05af79e0`, `round291heads.bin` SHA-256 `357b59c2a8194f26ab41392f7a1db55fa73ef8b1832ed516a79a812128930e9d`, independent 2-run exit code 0). Parent inputs match R290 published state (`pending290.tsv` `bd8270eb29c7418595562925550cee0845a822d9c4feb2bad778ecf8a6130756`, `open290.bin` `4eae1b118c0859e41b356ba4160263f8eec08495f5aaaf60f75e42c453db3e16`, `round290.bin` `c5bf43fcf586c1d0aad9c201a47693aad91e22a8a53878a034317662d70af8d0`). Wave 291 integrates a single-round record **276** unconditional primary-source confirmed citations (all 276 MainProvision: 105 cross-law [74 prose + 31 3-col yomikae table col0] + 171 same-law [12 prose + 159 3-col yomikae table]; advancing `0800_missing` S6a [78 confirmed] + `0900_missing_b02` B02_S1 [198 confirmed] and reducing remaining unconfirmed to 132,478) across 108 formal designs (`design1167.md`–`design1274.md`, incl. 15 zero-confirmed audit-only designs `design1167/1178/1194/1207/1208/1210/1213/1217/1228/1229/1233/1241/1242/1255/1261.md`; 93 adopting source laws -> 80 adopted destination laws within 177 union pinned current revisions): 127 `table_self_col0`, 49 `ch2_conj_chain_explicit`, 25 `table_self_col2`, 22 `x2_hdr_law_xml_official_title_pinned`, 12 `ch3_same_sent_douhou`, 12 `self_prose`, 8 `ch6_pinned_official_title_conj`, 8 `x2b_bare_single_leadin_lawnum`, 5 `table_self_col1`, 2 `ch3_same_sent_douhou_conj`, 2 `ch5_ctx_def_abbrev`, 2 `table_self_empty_col0_inherited_col2`, 1 `ch3b_same_sent_pinned_title_douhou`, 1 `x2_hdr_def_dict_title_pinned_opening`. Strictly held 15 citations (3 `clause_tail_exclusion_paren`, 3 `clause_tail_limiting_paren`, 3 `enclosing_conditional_paren`, 3 `trailing_paren_restriction`, 1 `ec21_fiscal_year_bounded`, 1 `ec27_subord_chain_hazard`, 1 `ec44_unenumerated_old_statute`) remain `未確定` in `pending291.tsv` and `open291.bin` without guessing or exclusion. Eighty-four newly required Wave 291 revision probes and 63 extended existing revision probes (preserving all 35 prior `S:` probes, +0 new `S:` probes) were registered in `egov_v2/future_wave_preflight.py` (total 1,038 revisions, 35 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 291 preflight (`preflight_ready`, 177 edition pins, 177/177 `common_body_projections` incl. 8 existing `S:` probes, `fixture-wave291` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 432/432 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1167 (`212AC0000000048` 恩給法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec21_fiscal_year_bounded` 1).
- **1168 (`306M10000040023` 無尽業法施行細則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1169 (`312AC0000000025` 森林保険法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1170 (`314AC0000000073` 船員保険法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1171 (`322AC0000000141` 職業安定法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1172 (`322AC0000000224` 戸籍法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1173 (`322CO0000000016` 地方自治法施行令 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1174 (`322M40000040093` 日本銀行国庫金取扱規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1175 (`322M40000040094` 支出官事務規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1176 (`322M40000040095` 出納官吏事務規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1177 (`322M40002000007` 事業附属寄宿舎規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1178 (`322R00000001004` 会計検査院法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec27_subord_chain_hazard` 1).
- **1179 (`323AC0000000025` 金融商品取引法 → 1 dst laws)**: accept **5**; strictly hold **0** (none).
- **1180 (`323AC0000000129` 医療情報基盤・診療報酬審査支払機構法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1181 (`323AC1000000194` 政治資金規正法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1182 (`323CO0000000074` 児童福祉法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1183 (`323M40000100023` 食品衛生法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1184 (`324AC0000000001` 教育公務員特例法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1185 (`324AC0000000121` 水先法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1186 (`324AC0000000187` 海上運送法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1187 (`324AC0000000193` 水防法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1188 (`324AC0000000210` 通訳案内士法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1189 (`324AC0000000267` 漁業法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1190 (`324M50000800049` 海上運送法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1191 (`324M50100000001` 労働委員会規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1192 (`325AC0000000073` 相続税法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1193 (`325AC0000000110` 資産再評価法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1194 (`325AC0000000129` 造船法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1195 (`325AC0000000132` 放送法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1196 (`325AC0000000226` 地方税法 → 1 dst laws)**: accept **9**; strictly hold **0** (none).
- **1197 (`325AC0000000239` 商品先物取引法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1198 (`325AC1000000100` 公職選挙法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1199 (`325AC1000000137` 漁港及び漁場の整備等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1200 (`325CO0000000071` 相続税法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1201 (`326AC0100000226` 診療放射線技師法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1202 (`326AC1000000193` 公営住宅法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1203 (`326AC1000000237` 税理士法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1204 (`326M50000040055` 税理士法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1205 (`326M50000040094` 特別調達資金会計官及び特別調達資金出納命令官支払事務規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1206 (`326M50000800074` 道路運送車両法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1207 (`326M50010000035` 家畜伝染病予防法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1208 (`327AC0000000229` 農地法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec44_unenumerated_old_statute` 1).
- **1209 (`327AC0000000346` 中小漁業融資保証法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1210 (`327AC1000000176` 宅地建物取引業法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1211 (`328AC1000000035` 飼料の安全性の確保及び品質の改善に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1212 (`328AC1000000182` 国家公務員退職手当法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1213 (`328CO0000000340` 学校教育法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1214 (`328CO0000000425` 私立学校教職員共済法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1215 (`328M50000100014` 麻薬及び向精神薬取締法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1216 (`328M50000800050` 航空機登録規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1217 (`329AC0000000119` 土地区画整理法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1218 (`329AC0000000164` 防衛省設置法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1219 (`329AC0000000182` 酪農及び肉用牛生産の振興に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1220 (`329CO0000000150` 関税法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1221 (`329CO0000000178` 防衛省組織令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1222 (`329CO0000000179` 自衛隊法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1223 (`329CO0000000180` 警察庁組織令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1224 (`330CO0000000047` 土地区画整理法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1225 (`330CO0000000221` 土地区画整理登記令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1226 (`331AC0000000114` 国の債権の管理等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1227 (`331AC0000000162` 地方教育行政の組織及び運営に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1228 (`331CO0000000290` 都市公園法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1229 (`331CO0000000339` 物品管理法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1230 (`332AC0000000167` 放射性同位元素等の規制に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1231 (`333AC0000000006` 銃砲刀剣類所持等取締法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1232 (`333AC0000000030` 地すべり等防止法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1233 (`333CO0000000362` 国民健康保険法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1234 (`334AC0000000121` 特許法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1235 (`334AC0000000127` 商標法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1236 (`335AC0000000105` 道路交通法 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1237 (`335AC0000000123` 障害者の雇用の促進等に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1238 (`335CO0000000069` 関税暫定措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1239 (`335CO0000000270` 道路交通法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1240 (`335M50000002060` 道路交通法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1241 (`335M50000400010` 特許法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1242 (`335M50002000006` じん肺法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **1243 (`336AC0000000147` 原子力損害の賠償に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1244 (`336M50000080023` 高等専門学校設置基準 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1245 (`336M50000100051` 児童扶養手当法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1246 (`337CO0000000016` 宅地造成及び特定盛土等規制法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1247 (`337CO0000000352` 地方公務員等共済組合法施行令 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **1248 (`337CO0000000403` 激甚災害に対処するための特別の財政援助等に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1249 (`337M50000002042` 合衆国軍隊等の行為等による被害者等に対する賠償金の支給等に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1250 (`337M5000008A001` 地方公務員等共済組合法施行規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1251 (`339AC0000000158` 漁業災害補償法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1252 (`339CO0000000224` 母子及び父子並びに寡婦福祉法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1253 (`340AC0000000033` 所得税法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1254 (`340AC0000000141` 母子保健法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1255 (`340CO0000000014` 河川法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1256 (`340CO0000000321` 金融商品取引法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1257 (`340CO0000000330` 新住宅市街地開発法等による不動産登記に関する政令 → 1 dst laws)**: accept **17**; strictly hold **0** (none).
- **1258 (`341AC0000000110` 流通業務市街地の整備に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1259 (`341M50000400050` 容器保安規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1260 (`342AC0000000121` 地方公務員災害補償法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1261 (`342CO0000000146` 登録免許税法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1262 (`342CO0000000292` 住民基本台帳法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1263 (`343M50002100001` 社会保険労務士法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1264 (`344AC0000000038` 都市再開発法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1265 (`344AC0000000057` 急傾斜地の崩壊による災害の防止に関する法律 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **1266 (`345AC0000000048` 著作権法 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **1267 (`406M50001000068` 電波監理審議会が行う審理及び意見の聴取に関する規則 → 1 dst laws)**: accept **24**; strictly hold **0** (none).
- **1268 (`409CO0000000324` 密集市街地における防災街区の整備の促進に関する法律施行令 → 1 dst laws)**: accept **8**; strictly hold **0** (none).
- **1269 (`412CO0000000479` 資産の流動化に関する法律施行令 → 2 dst laws)**: accept **11**; strictly hold **0** (none).
- **1270 (`412CO0000000480` 投資信託及び投資法人に関する法律施行令 → 1 dst laws)**: accept **11**; strictly hold **0** (none).
- **1271 (`414CO0000000362` 社債、株式等の振替に関する法律施行令 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1272 (`415AC0000000118` 地方独立行政法人法 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **1273 (`420M60000800037` 建築士法に基づく中央指定登録機関等に関する省令 → 1 dst laws)**: accept **60**; strictly hold **0** (none).
- **1274 (`426M60000200061` 動物用再生医療等製品の臨床試験の実施の基準に関する省令 → 1 dst laws)**: accept **9**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **276** unique IDs (`W291-01`: 200, `W291-03`: 4, `W291-04`: 57, `W291-06`: 15; roles: `ch2_conj_chain_explicit`: 49, `ch3_same_sent_douhou`: 12, `ch3_same_sent_douhou_conj`: 2, `ch3b_same_sent_pinned_title_douhou`: 1, `ch5_ctx_def_abbrev`: 2, `ch6_pinned_official_title_conj`: 8, `self_prose`: 12, `table_self_col0`: 127, `table_self_col1`: 5, `table_self_col2`: 25, `table_self_empty_col0_inherited_col2`: 2, `x2_hdr_def_dict_title_pinned_opening`: 1, `x2_hdr_law_xml_official_title_pinned`: 22, `x2b_bare_single_leadin_lawnum`: 8; layers: `MainProvision`: 276).
- Strictly held in this wave: **15** unique IDs (`clause_tail_exclusion_paren` 3, `clause_tail_limiting_paren` 3, `ec21_fiscal_year_bounded` 1, `ec27_subord_chain_hazard` 1, `ec44_unenumerated_old_statute` 1, `enclosing_conditional_paren` 3, `trailing_paren_restriction` 3), still `未確定` in `open291.bin` and `pending291.tsv`. No guesses, exclusions, or reclassifications.
- `pending291.tsv` / `open291.bin`: **132,478** (`pending290` 132,754 minus 276).
- `round291.bin`: **155,691** rows (`存在` 146,274 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 177 union pinned current editions (108 source + 91 destination, 22 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Fifteen audit-only partitions (`design1167/1178/1194/1207/1208/1210/1213/1217/1228/1229/1233/1241/1242/1255/1261.md`) contribute 0 rows to `round291.bin` and retain all 15 of their held IDs in `pending291.tsv` / `open291.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round291.lean` (`16,225,928` B) twice, independently, with exit code 0 (`Run 1: 4.2509s`, `Run 2: 3.8511s`).
