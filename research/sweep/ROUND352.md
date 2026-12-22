# Round 352 formal integration

[前次の未確定スナップショット](../../data/open351.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/round352.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/open352.bin)

Formal Lean 4.12.0 proof verified (`Round352.lean` SHA-256 `d089e417d5254bbb698703aaabb2b79717dab2057762b64c89adeb4e3ab661e4`, `round352.bin` SHA-256 `6a632e71213d343c9043baa0e437da3bf55cdd035e2ce279fffc04e6d3f75426`, `open352.bin` SHA-256 `c5b697ce91cdd3b8a9a7f1b095d713b6aad41e10a4f22e6bb522f8c1b2efffa2`, `round352heads.bin` SHA-256 `484fdef79b5fa43a6f654b12103aad1c42db584eca3ddf1f20b59c0a73bb8253`, two independent runs, exit code 0). Parent inputs match the published R351 state (`pending351.tsv` `a7ba85fe75fdce27d47d759e233f8850d5044b5e407a0e534438fb21eb809e9f`, `open351.bin` `65320c97b84ede3d342e67c9bce6b1d8100ab23cc77c7cecf79cf2cb716c0fc3`, `round351.bin` `82147def62718f2bfd3333f2dd761d4daaf6b124ac80e18bfcea5c8ee3318fc7`).

Round 352 publishes the eighth wave **`P6M08`** of **Phase 6A**: **1,032** Schema v1 citations confirmed from primary sources, from 169 source laws to 221 destination laws on 248 catalogue current revisions (730 same-law + 302 cross-law; MainProvision 1,029 + original SupplProvision 3; 74 rows from sentences past the former 400-character limit). The cumulative ledger grows to **192,146 rows** and **96,023** citations remain unconfirmed. Pockets: 396 `P6_K4b_PROSE_AND_LONG_V1`, 379 `P6_K4a_PAREN_V1`, 108 `P6_K1_INLAW_ABBREV_V1`, 72 `P6_K2a_TABLE_YOMI_V1`, 46 `P6_K3_BUNGO_V1`, 28 `P6_K2b_TABLE_NONYOMI_V1`, 3 `P6_K6_ORIG_SUPPL`. Every row of `round351.bin` is byte-unchanged, and the 16 references withdrawn in Round 351 remain unconfirmed.

## Citations held in this round

The wave contains 1,048 citations. Both tracks hold the same **16**, and each hold was re-proved from the API XML and the legacy XML separately (`upstream_bundle.held_proof` in the manifest):

- **6 rows, `ec192b`** (`316026`, `360512`, `360718`, `360794`, `634009`, `634011`): the phrase that the citing 読替表 replaces does not occur anywhere in the cited article of the current edition.
- **2 rows, `ec193`** (`516977`, `517136`): the table applies to 会社更生法, not to the citing law itself.
- **1 row, `ec199`** (`342252`): 「同法」 refers to 労働者派遣法 (昭和六十年法律第八十八号), not to 社会保険労務士法; the candidate came from the word 「社会保険労務士法人」.
- **2 rows, `ec200`** (`772706`, `772707`): the term that the citation says is defined in 第10条第4項 is absent there and stands in 第10項 and 第11項.
- **5 rows, `ec201`** (`422166`, `422168`–`422171`): the enumeration belongs to 鉱山保安法; the replaced phrase 「産業保安監督部長」 is absent from the cited articles of the citing law.

No replacement destination is asserted for any held row.

## Decisions

- **8375 (`212IO0000000369` 恩給給与規則 → 2 dst)**: accept **37**; strictly hold **0** (none).
- **8376 (`212M10000800004` 軌道運輸規程 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8377 (`212M10000808001` 軌道建設規程 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8378 (`302M10000010016` 陪審法施行規則 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8379 (`322AC1000000079` 国会法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8380 (`322M40010B50003` 合名会社等再建整備令施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8381 (`323AC0000000242` 水産業協同組合法 → 1 dst)**: accept **97**; strictly hold **0** (none).
- **8382 (`323AC1000000194` 政治資金規正法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8383 (`323CO0000000267` 地方財政法施行令 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8384 (`324AC0000000183` 協同組合による金融事業に関する法律 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8385 (`324CO0000000291` 旧日本占領地域に本店を有する会社の本邦内にある財産の整理に関する政令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8386 (`325AC0000000261` 地方公務員法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8387 (`325AC1000000202` 建築士法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8388 (`325M50000100031` 精神保健及び精神障害者福祉に関する法律施行規則 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8389 (`326AC1000000193` 公営住宅法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8390 (`326CO0000000146` 土地改良登記令 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8391 (`326M50000040100` 日本銀行特別調達資金出納取扱規程 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8392 (`326M50010000021` 農薬取締法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8393 (`327AC0000000229` 農地法 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8394 (`327CO0000000368` 防衛省の職員の給与等に関する法律施行令 → 2 dst)**: accept **19**; strictly hold **0** (none).
- **8395 (`327M50000002073` 地方公営企業法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8396 (`328AC0100000227` 労働金庫法 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8397 (`328CO0000000057` 麻薬及び向精神薬取締法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8398 (`328CO0000000240` 船員保険法施行令 → 2 dst)**: accept **11**; strictly hold **0** (none).
- **8399 (`328CO0000000340` 学校教育法施行令 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8400 (`328M50000800050` 航空機登録規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8401 (`329CO0000000051` 国税収納金整理資金に関する法律施行令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8402 (`329CO0000000179` 自衛隊法施行令 → 3 dst)**: accept **13**; strictly hold **0** (none).
- **8403 (`329M50000080026` 教育職員免許法施行規則 → 3 dst)**: accept **20**; strictly hold **0** (none).
- **8404 (`329R00000011011` 文化財保護法の規定による処分等に関する聴聞、意見の聴取及び審査請求規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8405 (`331AC0000000080` 空港法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8406 (`332AC0000000035` 特定多目的ダム法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8407 (`332AC0000000166` 核原料物質、核燃料物質及び原子炉の規制に関する法律 → 1 dst)**: accept **16**; strictly hold **0** (none).
- **8408 (`332CO0000000205` 高速自動車国道法施行令 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8409 (`332M50000100045` 水道法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8410 (`332M50004000012` 宅地建物取引業法施行規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8411 (`334AC0000000121` 特許法 → 2 dst)**: accept **34**; strictly hold **0** (none).
- **8412 (`334AC0000000160` 中小企業退職金共済法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8413 (`334CO0000000320` 自動車ターミナルの位置、構造及び設備の基準を定める政令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8414 (`334M50000010002` 供託規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8415 (`336M50000100005` 薬剤師法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8416 (`336M50004000028` 車両の通行の許可の手続等を定める省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8417 (`337CO0000000135` 国税通則法施行令 → 2 dst)**: accept **13**; strictly hold **0** (none).
- **8418 (`338CO0000000343` 共同溝の整備等に関する特別措置法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8419 (`338M50000040059` 財務諸表等の用語、様式及び作成方法に関する規則 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8420 (`338M50000100028` 老人福祉法施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8421 (`339M50000010023` 商業登記規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8422 (`340CO0000000014` 河川法施行令 → 2 dst)**: accept **8**; strictly hold **0** (none).
- **8423 (`340CO0000000321` 金融商品取引法施行令 → 4 dst)**: accept **69**; strictly hold **1** (`JP261214-316026` ec192b).
- **8424 (`340M50000040011` 所得税法施行規則 → 4 dst)**: accept **30**; strictly hold **0** (none).
- **8425 (`341AC0000000101` 首都圏近郊緑地保全法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8426 (`341M50000040055` 関税法施行規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8427 (`342AC0000000092` 炭鉱災害による一酸化炭素中毒症に関する特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8428 (`343M50002100001` 社会保険労務士法施行規則 → 1 dst)**: accept **1**; strictly hold **1** (`JP261214-342252` ec199).
- **8429 (`344AC0000000046` 租税条約等の実施に伴う所得税法、法人税法及び地方税法の特例等に関する法律 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8430 (`344CO0000000209` 漁業近代化資金融通法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8431 (`346AC0000000034` 預金保険法 → 2 dst)**: accept **23**; strictly hold **0** (none).
- **8432 (`346AC0000000111` 積立式宅地建物販売業法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8433 (`346CO0000000111` 預金保険法施行令 → 3 dst)**: accept **19**; strictly hold **3** (`JP261214-360512` ec192b, `JP261214-360718` ec192b, `JP261214-360794` ec192b).
- **8434 (`346M50000100033` 児童手当法施行規則 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8435 (`346M50002000027` 勤労者財産形成促進法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8436 (`348AC0000000072` 都市緑地法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8437 (`348M50000800009` 海上交通安全法施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8438 (`349M50000040023` 日本銀行財政融資資金出納及び計算整理規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8439 (`349M50000040042` 財政融資資金の管理及び運用の手続に関する規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8440 (`349M50010040001` 中小漁業融資保証法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8441 (`351AC0000000057` 特定商取引に関する法律 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8442 (`351M50000800025` 漁業経営の改善及び再建整備に関する特別措置法第十三条第一項の職業転換給付金の支給基準に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8443 (`353AC0000000025` 石油石炭税法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8444 (`354M50000010053` 土地家屋調査士法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8445 (`354M50000400077` 特定ガス消費機器の設置工事の監督に関する法律施行規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8446 (`357AC1000000064` 深海底鉱業暫定措置法 → 0 dst)**: accept **0**; strictly hold **5** (`JP261214-422166` ec201, `JP261214-422168` ec201, `JP261214-422169` ec201, `JP261214-422170` ec201, `JP261214-422171` ec201).
- **8447 (`358CO0000000181` 貸金業法施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8448 (`359M50000100017` 環境省関係浄化槽法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8449 (`360M50400000004` 遊技機の認定及び型式の検定等に関する規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8450 (`362AC0000000023` 地域雇用開発促進法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8451 (`401M50000200046` 肉用子牛生産安定等特別措置法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8452 (`402M50000800020` 貨物利用運送事業法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8453 (`403AC0000000071` 日本国との平和条約に基づき日本の国籍を離脱した者等の出入国管理に関する特例法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8454 (`403AC0000000109` 国家公務員の育児休業等に関する法律 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8455 (`403M50000100044` 救急救命士法施行規則 → 1 dst)**: accept **14**; strictly hold **0** (none).
- **8456 (`404AC0000000046` 獣医療法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8457 (`405AC0000000044` 協同組織金融機関の優先出資に関する法律 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8458 (`405M50000040014` 金融商品取引法第二条に規定する定義に関する内閣府令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8459 (`406AC0000000077` 不動産特定共同事業法 → 3 dst)**: accept **7**; strictly hold **0** (none).
- **8460 (`406CO0000000416` 不当廉売関税等に関する政令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8461 (`407M50000200017` 主要食糧の需給及び価格の安定に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8462 (`408AC0000000095` 金融機関等の更生手続の特例等に関する法律 → 4 dst)**: accept **47**; strictly hold **2** (`JP261214-516977` ec193, `JP261214-517136` ec193).
- **8463 (`409AC0000000049` 密集市街地における防災街区の整備の促進に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8464 (`409AC0000000123` 介護保険法 → 2 dst)**: accept **27**; strictly hold **0** (none).
- **8465 (`409M50000F40001` 自動車損害賠償保障法第二十八条の三第一項に規定する準備金の積立て等に関する命令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8466 (`410CO0000000178` 出入国管理及び難民認定法施行令 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8467 (`410CO0000000413` 介護保険の国庫負担金の算定等に関する政令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8468 (`410M50000100007` 美容師法施行規則 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8469 (`410M50000100011` 精神保健福祉士法施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8470 (`410M50000100099` 感染症の予防及び感染症の患者に対する医療に関する法律施行規則 → 1 dst)**: accept **11**; strictly hold **0** (none).
- **8471 (`411AC0000000136` 組織的な犯罪の処罰及び犯罪収益の規制等に関する法律 → 2 dst)**: accept **8**; strictly hold **0** (none).
- **8472 (`411M50000002031` 地球温暖化対策の推進に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8473 (`412AC0000000095` 農水産業協同組合の再生手続の特例等に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8474 (`412CO0000000256` 環境省組織令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8475 (`412CO0000000480` 投資信託及び投資法人に関する法律施行令 → 5 dst)**: accept **15**; strictly hold **0** (none).
- **8476 (`412M50000400192` 中小企業診断士の登録等及び試験に関する規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8477 (`412M5000100A003` 総務省聴聞手続規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8478 (`412M50400000004` 運転免許取得者等教育の認定に関する規則 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8479 (`413M60000010012` 法務局及び地方法務局の支局及び出張所設置規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8480 (`413M60000010015` 保護司の選考に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8481 (`413M60000100001` 厚生労働省組織規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8482 (`413M60000202016` 農林中央金庫法施行規則 → 2 dst)**: accept **19**; strictly hold **0** (none).
- **8483 (`413M60000800110` マンションの管理の適正化の推進に関する法律施行規則 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8484 (`414AC0000000041` 独立行政法人国立印刷局法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8485 (`414AC0000000192` 独立行政法人医薬品医療機器総合機構法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8486 (`414CO0000000407` 北朝鮮当局によって拉致された被害者等の支援に関する法律施行令 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8487 (`414M60000052001` 特別振替機関の監督に関する命令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8488 (`414M60000100054` 沖縄振興特別措置法に基づく就職指導等に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8489 (`414M60000800025` 気象測器検定規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8490 (`415CO0000000293` 独立行政法人鉄道建設・運輸施設整備支援機構法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8491 (`415CO0000000408` 電子署名等に係る地方公共団体情報システム機構の認証業務に関する法律施行令 → 2 dst)**: accept **15**; strictly hold **2** (`JP261214-634009` ec192b, `JP261214-634011` ec192b).
- **8492 (`415M60000080051` 独立行政法人日本スポーツ振興センターに関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8493 (`415M60400000015` インターネット異性紹介事業を利用して児童を誘引する行為の規制等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8494 (`415RJNJ24000000` 人事院規則二四―〇（検察官その他の職員の法科大学院への派遣） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8495 (`416CO0000000182` 独立行政法人中小企業基盤整備機構法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8496 (`416M60000100179` 医薬品及び医薬部外品の製造管理及び品質管理の基準に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8497 (`416M60000A00004` 都市計画区域外の景観重要樹木及び景観協定に関する省令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8498 (`417M60000010027` 船舶登記規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8499 (`417M60000200033` 動物用医薬品の製造販売後の調査及び試験の実施の基準に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8500 (`417M60000F00006` 鉱工業品及びその加工技術に係る日本産業規格への適合性の認証に関する省令 → 2 dst)**: accept **16**; strictly hold **0** (none).
- **8501 (`418M6000000A003` 郵便貯金銀行及び郵便保険会社に係る移行期間中の業務の制限等に関する命令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8502 (`418M60000010012` 会社法施行規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8503 (`418M60000080012` 大学の設置等の認可の申請及び届出に係る手続等に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8504 (`418M60000800110` 高齢者、障害者等の移動等の円滑化の促進に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8505 (`419CO0000000325` 前期高齢者交付金及び後期高齢者医療の国庫負担金の算定等に関する政令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8506 (`419CO0000000397` 地方公共団体の財政の健全化に関する法律施行令 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8507 (`419M60000002059` 有価証券の取引等の規制に関する内閣府令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8508 (`419M60000100129` 高齢者の医療の確保に関する法律施行規則 → 3 dst)**: accept **13**; strictly hold **0** (none).
- **8509 (`419M60000800074` 広域的地域活性化のための基盤整備に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8510 (`420AC0000000039` 観光圏の整備による観光旅客の来訪及び滞在の促進に関する法律 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8511 (`420M60000100002` 社会保障協定の実施に伴う国民年金法施行規則及び厚生年金保険法施行規則の特例等に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8512 (`421AC1000000037` 厚生年金保険の保険給付及び国民年金の給付の支払の遅延に係る加算金の支給に関する法律 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8513 (`421M60001000010` 汚染土壌処理業に関する省令 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8514 (`421M60400000011` 猟銃及び空気銃の取扱いに関する講習会等の開催に関する事務の一部を行わせることができる者の指定に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8515 (`421RJNJ08012007` 人事院規則八―一二（職員の任免） → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8516 (`423AC0000000052` 家事事件手続法 → 2 dst)**: accept **8**; strictly hold **0** (none).
- **8517 (`423AC0000000126` 特定Ｂ型肝炎ウイルス感染者給付金等の支給に関する特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8518 (`423CO0000000356` 公共施設等運営権登録令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8519 (`423M60000400067` 東日本大震災に対処するための中小企業における経営の承継の円滑化に関する法律施行規則の特例を定める省令 → 0 dst)**: accept **0**; strictly hold **2** (`JP261214-772706` ec200, `JP261214-772707` ec200).
- **8520 (`424M60000200033` 農林水産省関係福島復興再生特別措置法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8521 (`426AC0000000011` 地方法人税法 → 1 dst)**: accept **18**; strictly hold **0** (none).
- **8522 (`426AC0000000058` 少年院法 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8523 (`426AC1000000085` 地域自然資産区域における自然環境の保全及び持続可能な利用の推進に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8524 (`426M6000000A005` 行政手続における特定の個人を識別するための番号の利用等に関する法律別表の主務省令で定める事務を定める命令 → 9 dst)**: accept **9**; strictly hold **0** (none).
- **8525 (`426M60000100061` 家庭的保育事業等の設備及び運営に関する基準 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8526 (`427AC0000000033` 令和三年東京オリンピック競技大会・東京パラリンピック競技大会特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8527 (`428AC0000000089` 外国人の技能実習の適正な実施及び技能実習生の保護に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8528 (`428AC1000000101` 民間公益活動を促進するための休眠預金等に係る資金の活用に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8529 (`429M60000100125` 民間あっせん機関による養子縁組のあっせんに係る児童の保護等に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8530 (`429M60000742002` 民間公益活動を促進するための休眠預金等に係る資金の活用に関する法律施行規則 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8531 (`429M60000900002` 住宅宿泊事業法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8532 (`501M60000F00006` 電磁的記録に係る日本産業規格への適合性の認証に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8533 (`503AC1000000080` 中小事業主が行う事業に従事する者等の労働災害等に係る共済事業に関する法律 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8534 (`503M60000800075` 特定複合観光施設区域整備法に基づく設置運営事業等の監査及び会計に関する省令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8535 (`503M60001200007` 愛玩動物看護師養成所指定規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8536 (`503M62000000003` カジノ管理委員会の所管する法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8537 (`504M60000800085` 国土交通省の所管する法令に係る情報通信技術を利用する方法による国の歳入等の納付に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8538 (`504M62000800001` 特定複合観光施設区域整備法に基づくカジノ事業者又はカジノ施設供用事業者が行う設置運営事業等の監査及び会計に関する命令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8539 (`505AC1000000089` 特定不法行為等に係る被害者の迅速かつ円滑な救済に資するための日本司法支援センターの業務の特例並びに宗教法人による財産の処分及び管理の特例に関する法律 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8540 (`505M60800000001` 公害等調整委員会関係法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8541 (`506M60000400075` 貯留権等の登録に関する政令施行規則 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8542 (`506M60200000003` 公正取引委員会関係特定受託事業者に係る取引の適正化等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8543 (`507M60001000022` 資源循環の促進のための再資源化事業等の高度化に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8544 (`507M60400000008` 国家公安委員会における重要経済安保情報の保護に関する規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8545 (`508M60000010025` 企業価値担保登記規則 → 1 dst)**: accept **1**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,032** unique IDs (`W352-01`: 97, `W352-02`: 3, `W352-03`: 454, `W352-04`: 352, `W352-05`: 12, `W352-06`: 114; layers: `MainProvision`: 1,029, original `SupplProvision`: 3 [`405445`, `803189`, `803253`]).
- Table cells: 100 table-pocket rows + 0 prose-pocket rows inside a table cell (located from the pinned XML).
- Partitions: 171, of which 169 adopt at least one row; 8446 and 8519 adopt none.
- `pending352.tsv` / `open352.bin`: **96,023** (`pending351` 97,055 minus 1,032).
- `round352.bin`: **192,146** rows (`存在` 182,729 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v1 rows 185,574, Schema v2 rows 6,572 (byte-unchanged).
- Conservation: 192,146 + 96,023 = 288,169 (`11476` is in both ledgers), proved in Lean together with the 36 citations that must stay open.

## Editions and verification

All 248 current editions record the API XML SHA-256 and the legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). Every source and anchor article is read from both and must agree. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round352.lean` (`31,093,004` B; theorems `house` 1, `ledger` 3, `section` 1, `structure` 47, `vnode` 11, `vnode_skipped_absent` 11, `vnode_skipped_item_not_needed` 3, `xml` 8) twice, independently, with exit code 0 (`Run 1: 13.9604s`, `Run 2: 13.7086s`).
