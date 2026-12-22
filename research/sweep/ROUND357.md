# Round 357 formal integration

[前次の未確定スナップショット](../../data/open356.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/round357.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/open357.bin)

Formal Lean 4.12.0 proof verified (`Round357.lean` SHA-256 `2f33387e95002a9f3b333de3d70bff45bcba8590b687e654127bfa47ca15d005`, `round357.bin` SHA-256 `fbfa93445fee465e975f366ff2b70da2f1394b4005b7e4c0b69ccf8e717908ac`, `open357.bin` SHA-256 `9a4d23cc3c161ae2805ba9af2d2696249189539a6a3a0e0eb52c03ff9f0c7ff9`, `round357heads.bin` SHA-256 `c1b78c6fb520db1adf78f637f419ffac0d03a4926e9af9177c795aab50860d6f`, two independent runs, exit code 0). Parent inputs match the published R356 state (`pending356.tsv` `f38243e3413936c11779e1accbc19be18c5f932dfc6fbc3954c9122f2d59f713`, `open356.bin` `43655017864af2e275117e8b7bc314fc03d48fb6d1d227652a9b38c1d2fc15e0`, `round356.bin` `5fecb0935abd9b9b34aaf7a03883e2c3a0819520a47c7411843c2e360bc69b18`).

Round 357 publishes **`P6M11`**, the eleventh and final Schema v1 wave of **Phase 6A**: **1,036** Schema v1 citations confirmed from primary sources, from 171 source laws to 203 destination laws on 229 catalogue current revisions (670 same-law + 366 cross-law; MainProvision 1,035 + original SupplProvision 1; 45 rows from sentences past the former 400-character limit). The cumulative ledger grows to **195,191 rows** (past 195,000) and **92,978** citations remain unconfirmed (below 93,000 for the first time). Pockets: 368 `P6_K4b_PROSE_AND_LONG_V1`, 306 `P6_K4a_PAREN_V1`, 201 `P6_K1_INLAW_ABBREV_V1`, 80 `P6_K2a_TABLE_YOMI_V1`, 60 `P6_K2b_TABLE_NONYOMI_V1`, 20 `P6_K3_BUNGO_V1`, 1 `P6_K6_ORIG_SUPPL`. Every row of `round356.bin` is byte-unchanged, and the 71 references withdrawn in Rounds 351, 353 and 355 remain unconfirmed.

## Citations held in this round

The wave contains 1,048 citations. Both tracks hold the same **12**, and each hold was re-proved from the API XML and the legacy XML separately (`upstream_bundle.held_proof` in the manifest). All 12 were already held when the wave was prepared; the review of all 1,048 rows for this round found no further defect.

- **2 rows, `ec193`** (`745003`, `745009`): 資金決済法第62条の17の読替表は導入文で金融商品取引法の規定を読み替えるものと明示しており、上欄の条番号は金融商品取引法の条であって資金決済法の条ではない。
- **2 rows, `ec192b`** (`098920`, `637190`): the phrase that the 読替表 replaces does not occur in the cited unit of the current edition (会社法第874条第1号; 公的個人認証法施行規則第5条第2項「対し、」).
- **5 rows, `ec204`** (`644514`, `644515`, `744839`, `744983`, `745065`): a bare article number follows another law named earlier in the same sentence (事態対処法 / 銀行法); the owner cannot be decided mechanically, so the row is held.
- **3 rows, `ec206x`** (`329561`, `329562`, `853996`): the term defined before 「（…において同じ。）」 does not occur in the cited article as cut out by the guard.

No replacement destination is asserted for any held row.

## Decisions

- **8888 (`130IO0000000382` 砂防法施行規程 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8889 (`139M10000200027` 国有林野台帳規程 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8890 (`211M10000040008` 政府保管有価証券取扱規程 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8891 (`306AC0000000042` 無尽業法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8892 (`315M10000100005` 船員保険法施行規則 → 3 dst)**: accept **14**; strictly hold **0** (none).
- **8893 (`317M10000800003` 鉄道運輸規程 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8894 (`323AC0000000103` 公認会計士法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8895 (`323CO0000000326` 医療法施行令 → 4 dst)**: accept **16**; strictly hold **0** (none).
- **8896 (`323M40000100023` 食品衛生法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8897 (`324CO0000000295` 土地改良法施行令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8898 (`324M50000800030` 航路標識法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8899 (`324M50004000016` 測量法施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8900 (`325AC0000000073` 相続税法 → 2 dst)**: accept **15**; strictly hold **0** (none).
- **8901 (`325AC0000000218` 港湾法 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8902 (`325AC1000000228` 土地家屋調査士法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8903 (`325CO0000000280` 商品先物取引法施行令 → 2 dst)**: accept **4**; strictly hold **1** (`JP261214-098920` ec192b).
- **8904 (`325M50004000038` 建築士法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8905 (`326AC0100000219` 土地収用法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8906 (`326CO0000000250` 道路運送法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8907 (`326M50010000040` 国有林野の管理経営に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8908 (`326R00000011008` 特別史跡名勝天然記念物又は史跡名勝天然記念物の管理に関する届出書等に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8909 (`327M50000100032` 母体保護法施行規則 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8910 (`327M50001000024` 電波監理審議会規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8911 (`329AC0000000061` 関税法 → 2 dst)**: accept **35**; strictly hold **0** (none).
- **8912 (`329AC0000000119` 土地区画整理法 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8913 (`329AC0000000143` へき地教育振興法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8914 (`329CO0000000305` 建設機械登記令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8915 (`329M50000002023` 地方税法施行規則 → 1 dst)**: accept **17**; strictly hold **0** (none).
- **8916 (`330AC0000000104` 地方揮発油税法 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8917 (`331AC0000000079` 都市公園法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8918 (`332AC0000000055` 揮発油税法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8919 (`332CO0000000048` とん税法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8920 (`332M50000100041` 自然公園法施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8921 (`333CO0000000033` 銃砲刀剣類所持等取締法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8922 (`334AC0000000123` 実用新案法 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8923 (`334AC0000000135` 接収貴金属等の処理に関する法律 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8924 (`334M50000040010` 国家公務員宿舎法施行規則 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8925 (`335AC0000000037` 知的障害者福祉法 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8926 (`335AC0000000139` 電気工事士法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8927 (`335M50000080011` 社会教育調査規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8928 (`335M50000400034` 実用新案登録令施行規則 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8929 (`336CO0000000011` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行令 → 2 dst)**: accept **41**; strictly hold **0** (none).
- **8930 (`336M50000008006` 消防法施行規則 → 1 dst)**: accept **11**; strictly hold **0** (none).
- **8931 (`337AC0000000066` 国税通則法 → 2 dst)**: accept **19**; strictly hold **0** (none).
- **8932 (`337CO0000000044` 原子力損害の賠償に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8933 (`337CO0000000215` 公立高等学校の適正配置及び教職員定数の標準等に関する法律施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8934 (`339AC0000000118` 労働災害防止団体法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8935 (`339CO0000000188` 中小企業退職金共済法施行令 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8936 (`341CO0000000005` 石油ガス税法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8937 (`341M50000400053` 一般高圧ガス保安規則 → 1 dst)**: accept **29**; strictly hold **2** (`JP261214-329561` ec206x, `JP261214-329562` ec206x).
- **8938 (`342AC0000000081` 住民基本台帳法 → 1 dst)**: accept **16**; strictly hold **0** (none).
- **8939 (`342CO0000000108` 印紙税法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8940 (`342M50000008027` 地方公務員災害補償法施行規則 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8941 (`344RJNJ09008000` 人事院規則九―八（初任給、昇格、昇給等の基準） → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8942 (`345AC0000000090` 情報処理の促進に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8943 (`346CO0000000257` コンテナーに関する通関条約及び国際道路運送手帳による担保の下で行なう貨物の国際運送に関する通関条約（ＴＩＲ条約）の実施に伴う関税法等の特例に関する法律施行令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8944 (`346M50000800038` 海洋汚染等及び海上災害の防止に関する法律施行規則 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8945 (`346M50002000024` 高年齢者等の雇用の安定等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8946 (`347AC0000000085` 自然環境保全法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8947 (`347M50000042001` 沖縄振興開発金融公庫法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8948 (`347M50002000036` 有機溶剤中毒予防規則 → 1 dst)**: accept **13**; strictly hold **0** (none).
- **8949 (`348RJNJ16000000` 人事院規則一六―〇（職員の災害補償） → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8950 (`348RJNJ16002000` 人事院規則一六―二（在外公館に勤務する職員、船員である職員等に係る災害補償の特例） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8951 (`350AC0000000084` 石油コンビナート等災害防止法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8952 (`350AC0000000096` 石油の備蓄の確保等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8953 (`351M50000400004` 特定設備検査規則 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8954 (`352M50000040032` 国税局課税部等の統括国税調査官等の所掌に属する事務の範囲を定める省令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8955 (`352M50000800019` 海上衝突予防法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8956 (`354AC0000000004` 民事執行法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8957 (`355CO0000000259` 外国為替及び外国貿易法における主務大臣を定める政令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8958 (`355M50000200034` 農業経営基盤強化促進法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8959 (`357M50000002041` 住宅・土地統計調査規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8960 (`358M50400000001` 警備業の要件に関する規則 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8961 (`359AC0000000068` たばこ事業法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8962 (`360M50001000027` 電気通信主任技術者規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8963 (`362M50000100050` 社会福祉士介護福祉士養成施設指定規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8964 (`363M50000002001` 核燃料物質又は核燃料物質によつて汚染された物の第二種廃棄物埋設の事業に関する規則 → 2 dst)**: accept **12**; strictly hold **0** (none).
- **8965 (`402AC0000000070` 食鳥処理の事業の規制及び食鳥検査に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8966 (`403AC0000000069` 地価税法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8967 (`404AC0000000076` 地方拠点都市地域の整備及び産業業務施設の再配置の促進に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8968 (`404CO0000000365` 自動車から排出される窒素酸化物及び粒子状物質の特定地域における総量の削減等に関する特別措置法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8969 (`406AC0000000033` 一般職の職員の勤務時間、休暇等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8970 (`407AC0000000011` 阪神・淡路大震災の被災者等に係る国税関係法律の臨時特例に関する法律 → 1 dst)**: accept **20**; strictly hold **0** (none).
- **8971 (`407AC0000000105` 保険業法 → 2 dst)**: accept **60**; strictly hold **0** (none).
- **8972 (`407AC0000000123` 建築物の耐震改修の促進に関する法律 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8973 (`408CO0000000216` 塩事業法施行令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8974 (`408M50000040008` 損害保険料率算出団体に関する法律の規定による公開の意見聴取に関する内閣府令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8975 (`409CO0000000284` 航空法関係手数料令 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8976 (`410AC1000000007` 特定非営利活動促進法 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8977 (`410AC1000000132` 金融機能の再生のための緊急措置に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8978 (`410CO0000000412` 介護保険法施行令 → 3 dst)**: accept **26**; strictly hold **0** (none).
- **8979 (`410M50000100012` 精神保健福祉士短期養成施設等及び精神保健福祉士一般養成施設等指定規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8980 (`410M50000100074` 言語聴覚士法施行規則 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8981 (`410M50000400054` 発電所の設置又は変更の工事の事業に係る計画段階配慮事項の選定並びに当該計画段階配慮事項に係る調査、予測及び評価の手法に関する指針、環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針並びに環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8982 (`410M50000800039` 港湾環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針、環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8983 (`410M50004000014` 新住宅市街地開発事業に係る環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針、環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **17**; strictly hold **0** (none).
- **8984 (`411M50000100037` 指定居宅サービス等の事業の人員、設備及び運営に関する基準 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8985 (`412CO0000000268` 地方財政審議会令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8986 (`412CO0000000293` 総合資源エネルギー調査会令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8987 (`412RJNJ14021000` 人事院規則一四―二一（株式所有により営利企業の経営に参加し得る地位にある職員の報告等） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8988 (`413AC0000000050` 確定給付企業年金法 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8989 (`413AC0000000065` ポリ塩化ビフェニル廃棄物の適正な処理の推進に関する特別措置法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8990 (`413M60000080037` 国立研究開発法人防災科学技術研究所に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8991 (`413M60001000023` ポリ塩化ビフェニル廃棄物の適正な処理の推進に関する特別措置法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8992 (`414AC0000000087` 使用済自動車の再資源化等に関する法律 → 2 dst)**: accept **8**; strictly hold **0** (none).
- **8993 (`414AC0000000128` 独立行政法人農林漁業信用基金法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8994 (`414M60000040066` 分離適格振替国債の指定等に関する省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8995 (`414M60000200052` 農林漁業法人等に対する投資の円滑化に関する特別措置法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8996 (`414M60001000029` 土壌汚染対策法施行規則 → 1 dst)**: accept **24**; strictly hold **0** (none).
- **8997 (`415CO0000000486` 地方独立行政法人法施行令 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8998 (`415CO0000000507` 個人情報の保護に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8999 (`415CO0000000546` 法科大学院への裁判官及び検察官その他の一般職の国家公務員の派遣に関する法律施行令 → 4 dst)**: accept **5**; strictly hold **0** (none).
- **9000 (`415M60000008120` 電子署名等に係る地方公共団体情報システム機構の認証業務に関する法律施行規則 → 2 dst)**: accept **6**; strictly hold **1** (`JP261214-637190` ec192b).
- **9001 (`415M60000200094` 国立研究開発法人農業・食品産業技術総合研究機構の農業・食品産業技術研究等業務及び農業機械化促進業務に係る財務及び会計並びに人事管理に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9002 (`415M60000200095` 独立行政法人農業者年金基金法施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **9003 (`415M600017C0001` 遺伝子組換え生物等の使用等の規制による生物の多様性の確保に関する法律施行規則 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **9004 (`416AC0000000112` 武力攻撃事態等における国民の保護のための措置に関する法律 → 1 dst)**: accept **2**; strictly hold **2** (`JP261214-644514` ec204, `JP261214-644515` ec204).
- **9005 (`416AC0000000116` 武力攻撃事態及び存立危機事態における外国軍用品等の海上輸送の規制に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9006 (`416AC0000000154` 信託業法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9007 (`416CO0000000240` 金融機能の強化のための特別措置に関する法律施行令 → 2 dst)**: accept **22**; strictly hold **0** (none).
- **9008 (`416CO0000000379` 不動産登記令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9009 (`416M60000002107` 信託業法施行規則 → 2 dst)**: accept **14**; strictly hold **0** (none).
- **9010 (`416M60000200107` 動物用医薬品等取締規則 → 3 dst)**: accept **76**; strictly hold **0** (none).
- **9011 (`416M60001A00001` 景観行政団体及び景観計画に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9012 (`417CO0000000055` 市町村の合併の特例に関する法律施行令 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **9013 (`417M60000200019` 動物用医薬品、動物用医薬部外品及び動物用再生医療等製品の品質管理の基準に関する省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9014 (`418AC0000000004` 石綿による健康被害の救済に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9015 (`418AC0000000048` 一般社団法人及び一般財団法人に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **9016 (`418M60000100171` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく指定障害福祉サービスの事業等の人員、設備及び運営に関する基準 → 1 dst)**: accept **11**; strictly hold **0** (none).
- **9017 (`418M60000100174` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく障害福祉サービス事業の設備及び運営に関する基準 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9018 (`418M60001FFA002` 温室効果ガス算定排出量等の報告等に関する命令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9019 (`419CO0000000367` 株式会社商工組合中央金庫法施行令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **9020 (`419M60000010028` 一般社団法人及び一般財団法人に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9021 (`419M60000100151` 厚生年金保険の保険給付及び保険料の納付の特例等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9022 (`419M60400000011` 被留置者の留置に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9023 (`420M60000008008` 地方公共団体の財政の健全化に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **9024 (`420M60000200010` 水産業協同組合法施行規則 → 2 dst)**: accept **74**; strictly hold **0** (none).
- **9025 (`421AC0000000050` 消費者安全法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9026 (`421AC0000000059` 資金決済に関する法律 → 1 dst)**: accept **14**; strictly hold **5** (`JP261214-744839` ec204, `JP261214-744983` ec204, `JP261214-745003` ec193, `JP261214-745009` ec193, `JP261214-745065` ec204).
- **9027 (`421M60001FC8002` 技術研究組合法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9028 (`422AC0000000018` 高等学校等就学支援金の支給に関する法律 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **9029 (`422AC0000000067` 地域資源を活用した農林漁業者等による新事業の創出等及び地域の農林水産物の利用促進に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9030 (`423CO0000000015` 地域資源を活用した農林漁業者等による新事業の創出等及び地域の農林水産物の利用促進に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9031 (`423M60000408001` 経済センサス活動調査規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **9032 (`424CO0000000016` 復興特別所得税に関する政令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **9033 (`424CO0000000017` 復興特別法人税に関する政令 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **9034 (`425AC0000000027` 行政手続における特定の個人を識別するための番号の利用等に関する法律 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **9035 (`425AC0000000051` 株式会社海外需要開拓支援機構法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9036 (`425AC0000000098` 産業競争力強化法 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **9037 (`426CO0000000377` 地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律施行令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **9038 (`426M6000000A003` 行政手続における特定の個人を識別するための番号の利用等に関する法律施行規則 → 3 dst)**: accept **8**; strictly hold **0** (none).
- **9039 (`426M60000102012` 北朝鮮当局によって拉致された被害者等の支援に関する法律第十四条に規定する情報の提供に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9040 (`427M60000010011` 総合法律支援法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9041 (`428M60000100094` 厚生労働省関係地域再生法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9042 (`428M60000400023` みなし小売電気事業者特定小売供給約款料金算定規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9043 (`428M60400000001` 国家公安委員会審査請求手続規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **9044 (`430AC0000000049` 所有者不明土地の利用の円滑化等に関する特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9045 (`430AC0000000061` 船舶の再資源化解体の適正な実施に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9046 (`431AC0000000004` 特別法人事業税及び特別法人事業譲与税に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **9047 (`502AC0000000038` 特定デジタルプラットフォームの透明性及び公正性の向上に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9048 (`503M60000002035` 金融サービス仲介業者等に関する内閣府令 → 3 dst)**: accept **12**; strictly hold **1** (`JP261214-853996` ec206x).
- **9049 (`504AC0000000015` 令和九年に開催される国際園芸博覧会の準備及び運営のために必要な特別措置に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9050 (`504M60400000008` 運転免許取得者等検査の認定に関する規則 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **9051 (`505M60000002039` 内閣府の所管するこども家庭庁関係法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9052 (`505M60000002049` 為替取引分析業者に関する内閣府令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **9053 (`506AC0000000061` 食料供給困難事態対策法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9054 (`507M60000002067` 企業価値担保権に関する信託業務に関する内閣府令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9055 (`507M60000002093` 子ども・子育て支援納付金の算定等に関する内閣府令 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **9056 (`507M60000040031` 防衛特別法人税に関する省令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **9057 (`508M60001540001` 使用済指定再資源化製品の自主回収・再資源化事業計画の認定等に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **9058 (`508M60400000008` 盗難特定金属製物品の処分の防止等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,036** unique IDs (`W357-01`: 127, `W357-02`: 8, `W357-03`: 438, `W357-04`: 350, `W357-05`: 7, `W357-06`: 106; layers: `MainProvision`: 1,035, original `SupplProvision`: 1 [`597059`]).
- Table cells: 140 table-pocket rows + 0 other rows inside a table cell (located from the pinned XML).
- Partitions: 171, all of which adopt at least one row (holds in 8903, 8937, 9000, 9004, 9026 and 9048).
- `pending357.tsv` / `open357.bin`: **92,978** (`pending356` 94,014 minus 1,036).
- `round357.bin`: **195,191** rows (`存在` 185,774 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v1 rows 188,619, Schema v2 rows 6,572 (byte-unchanged).
- Conservation: 195,191 + 92,978 = 288,169 (`11476` is in both ledgers), proved in Lean together with the 135 citations that must stay open and the tracking of the 260,046-ID cohort (`523505`, withdrawn in Round 355, is the only open ID outside it).
- With this round all eleven Schema v1 waves of Phase 6A (`P6M01`..`P6M11`) are published; only the Schema v2 wave `P6V2_01` (930 citations) remains in Phase 6A.

## Editions and verification

All 229 current editions record the API XML SHA-256 and the legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). Every source and anchor article is read from both and must agree. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round357.lean` (`33,295,753` B; theorems `house` 1, `ledger` 4, `section` 1, `structure` 48, `vnode` 11, `vnode_skipped_absent` 11, `vnode_skipped_item_not_needed` 3, `xml` 8) twice, independently, with exit code 0 (`Run 1: 18.3041s`, `Run 2: 18.4345s`).
