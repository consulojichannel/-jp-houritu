# Round 354 formal integration

[前次の未確定スナップショット](../../data/open353.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/104e7a41b4333f00825ec930a4384585bab3f497/data/round354.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/104e7a41b4333f00825ec930a4384585bab3f497/data/open354.bin)

Formal Lean 4.12.0 proof verified (`Round354.lean` SHA-256 `28c75aaf846be3a19c6986e169aaab45ac1b1baaff5a4afacfa1c0196136d49c`, `round354.bin` SHA-256 `bdfe638464389710da6e59dc792519db91f0ada17e72dfa69c3d4eb597218509`, `open354.bin` SHA-256 `d3ad59a6eb14b72fa82c10870f3cfb7822e9c37458882a220438646794fd44c3`, `round354heads.bin` SHA-256 `ebabb0cbb8624ba30cd2b6503b192fc1ddbb3dc15beb0c05381951767a9abedb`, two independent runs, exit code 0). Parent inputs match the published R353 state (`pending353.tsv` `f1f67e263862d86f2387bacee4f3c7e5a5b0717935964516121faddef4e98bea`, `open353.bin` `bde8cbc9260d7296657ac9c098bd34753fa2e5d22883e10b627e089c278b11ab`, `round353.bin` `3759100b69de971801679e5433feff17261f1243979585464593afb60b6535d4`).

Round 354 publishes the ninth wave **`P6M09`** of **Phase 6A**: **1,021** Schema v1 citations confirmed from primary sources, from 168 source laws to 207 destination laws on 239 catalogue current revisions (796 same-law + 225 cross-law; MainProvision 1,019 + original SupplProvision 2; 25 rows from sentences past the former 400-character limit). The cumulative ledger grows to **193,138 rows** and **95,031** citations remain unconfirmed. Pockets: 372 `P6_K4b_PROSE_AND_LONG_V1`, 341 `P6_K4a_PAREN_V1`, 120 `P6_K2b_TABLE_NONYOMI_V1`, 80 `P6_K2a_TABLE_YOMI_V1`, 71 `P6_K1_INLAW_ABBREV_V1`, 35 `P6_K3_BUNGO_V1`, 2 `P6_K6_ORIG_SUPPL`. Every row of `round353.bin` is byte-unchanged, and the 45 references withdrawn in Rounds 351 and 353 remain unconfirmed.

## Citations held in this round

The wave contains 1,048 citations. Both tracks hold the same **27**, and each hold was re-proved from the API XML and the legacy XML separately (`upstream_bundle.held_proof` in the manifest). 11 were already held when the wave was prepared; 16 were added by the review of all 1,048 rows for this round (`ec204`–`ec206`).

- **2 rows, `ec176`** (`407769`, `407770`): the citation stands only inside a phrase that the 読替表 deletes.
- **9 rows, `ec192b`** (`699280`, `699281`, `699327`, `699328`, `699335`, `699336`, `699373`, `699374`, `795537`): the phrase that the 読替表 replaces does not occur anywhere in the cited article of the current edition.
- **9 rows, `ec204`**: the article number belongs to an enumeration headed by another law, not to the citing law itself — 暴力団対策法 (`477573`), 廃棄物処理法 (`773331`), デジタル放送の標準方式 (`768732`, `768735`, `768738`, `768739`, `768741`, `768743`, `768745`).
- **2 rows, `ec205`** (`365464`, `365466`): 管理票の写しの送付 stands in paragraph 6 of 廃棄物処理法第12条の5, not in the cited paragraph 5.
- **5 rows, `ec206`** (`522629`, `602034`, `602086`, `698367`, `698368`): the defined term is absent from the cited paragraph or item and stands in another one of the same article.

No replacement destination is asserted for any held row.

## Decisions

- **8546 (`132M10001000024` 船舶法施行細則 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8547 (`306AC0000000015` 抵当証券法 → 3 dst)**: accept **5**; strictly hold **0** (none).
- **8548 (`308AC0000000021` 農村負債整理組合法 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8549 (`309M10001000006` 船舶設備規程 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8550 (`322M40010B72004` 昭和二十二年総理庁令、大蔵省令、外務省令、商工省令、運輸省令、農林省令、厚生省令、司法省令第四号（閉鎖機関の債務の弁済等に関する命令） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8551 (`323AC0000000025` 金融商品取引法 → 1 dst)**: accept **70**; strictly hold **0** (none).
- **8552 (`323AC0000000122` 風俗営業等の規制及び業務の適正化等に関する法律 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8553 (`323AC0000000193` 損害保険料率算出団体に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8554 (`323CO0000000242` 競馬法施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8555 (`323M40000341001` 消費生活協同組合法施行規則 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8556 (`324AC0000000100` 建設業法 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8557 (`324CO0000000408` 産業標準化法に基づく登録申請手数料の額等を定める政令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8558 (`325AC0000000264` 中小企業信用保険法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8559 (`325AC1000000100` 公職選挙法 → 2 dst)**: accept **26**; strictly hold **0** (none).
- **8560 (`325M50000002013` 公職選挙法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8561 (`325M50004000040` 建築基準法施行規則 → 2 dst)**: accept **31**; strictly hold **0** (none).
- **8562 (`325M50010000095` 漁船法施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8563 (`326AC1000000285` 博物館法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8564 (`326M50000400002` 鉱業法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8565 (`326M50010000023` 農業委員会等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8566 (`327AC0000000266` 防衛省の職員の給与等に関する法律 → 2 dst)**: accept **17**; strictly hold **0** (none).
- **8567 (`327M50000080004` 学校基本調査規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8568 (`327R00000001003` 計算証明規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8569 (`328M50000002067` 恩給給与細則 → 1 dst)**: accept **19**; strictly hold **0** (none).
- **8570 (`328M50000800042` 臨時船舶建造調整法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8571 (`328M50000800081` 鉄道軌道整備法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8572 (`329CO0000000155` 関税定率法施行令 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8573 (`329M50000400052` 航空機製造事業法施行規則 → 2 dst)**: accept **13**; strictly hold **0** (none).
- **8574 (`330AC0000000037` 輸入品に対する内国消費税の徴収等に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8575 (`330CO0000000027` 鉱害賠償登録令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8576 (`331AC1000000177` 旧軍人等の遺族に対する恩給等の特例に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8577 (`331CO0000000346` 消防団員等公務災害補償等責任共済等に関する法律施行令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8578 (`332AC0000000106` 駐車場法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8579 (`332M50000002083` 試験研究の用に供する原子炉等の設置、運転等に関する規則 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8580 (`333AC0000000006` 銃砲刀剣類所持等取締法 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8581 (`333AC0000000106` 企業担保法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8582 (`333AC0000000128` 国家公務員共済組合法 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8583 (`333CO0000000207` 国家公務員共済組合法施行令 → 4 dst)**: accept **11**; strictly hold **0** (none).
- **8584 (`334CO0000000147` 下水道法施行令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8585 (`334M50000800046` 港湾運送事業法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8586 (`334M50002000016` 最低賃金法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8587 (`335M50000100012` 国民年金法施行規則 → 2 dst)**: accept **21**; strictly hold **0** (none).
- **8588 (`336RJNJ09034000` 人事院規則九―三四（初任給調整手当） → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8589 (`337AC0000000100` 建築物用地下水の採取の規制に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8590 (`337M50000008017` 普通交付税に関する省令 → 4 dst)**: accept **32**; strictly hold **0** (none).
- **8591 (`338M50000040025` 戦没者等の妻に対する特別給付金支給法第四条第二項の規定により発行する国債の発行交付等に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8592 (`338M50000800041` 船舶安全法施行規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8593 (`339AC0000000170` 電気事業法 → 1 dst)**: accept **13**; strictly hold **0** (none).
- **8594 (`340AC0000000034` 法人税法 → 1 dst)**: accept **37**; strictly hold **0** (none).
- **8595 (`340AC0000000156` 石油ガス税法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8596 (`340CO0000000282` 砂糖及びでん粉の価格調整に関する法律施行令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8597 (`341AC0000000114` 首都圏、近畿圏及び中部圏の近郊整備地帯等の整備のための国の財政上の特別措置に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8598 (`342AC0000000103` 近畿圏の保全区域の整備に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8599 (`343CO0000000142` 信用金庫法施行令 → 4 dst)**: accept **8**; strictly hold **0** (none).
- **8600 (`343M50004400001` 砂利の採取計画等に関する規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8601 (`344CO0000000232` 都市再開発法施行令 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8602 (`344M50000040016` 関税定率法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8603 (`344M50004000049` 都市計画法施行規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8604 (`346CO0000000300` 廃棄物の処理及び清掃に関する法律施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8605 (`346M50000100035` 廃棄物の処理及び清掃に関する法律施行規則 → 2 dst)**: accept **52**; strictly hold **2** (`JP261214-365464` ec205, `JP261214-365466` ec205).
- **8606 (`346M50000400027` ガス用品の技術上の基準等に関する省令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8607 (`347CO0000000284` 公有地の拡大の推進に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8608 (`348CO0000000317` 物品の一時輸入のための通関手帳に関する通関条約（ＡＴＡ条約）の実施に伴う関税法等の特例に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8609 (`349CO0000000387` 国土利用計画法施行令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8610 (`349M50002000030` 労働者災害補償保険特別支給金支給規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8611 (`350AC0000000028` 作業環境測定法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8612 (`351CO0000000295` 特定商取引に関する法律施行令 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8613 (`351M50002000038` 障害者の雇用の促進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8614 (`352M50000400024` 揮発油等の品質の確保等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **2** (`JP261214-407769` ec176, `JP261214-407770` ec176).
- **8615 (`353CO0000000382` 特定鉱業権関係登録令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8616 (`354M50002000018` 粉じん障害防止規則 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8617 (`355AC0000000086` 農住組合法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8618 (`357M50000040013` 長期信用銀行法施行規則 → 3 dst)**: accept **20**; strictly hold **0** (none).
- **8619 (`358M50000002001` 警備業法施行規則 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8620 (`358M50000800038` 海洋汚染等及び海上災害の防止に関する法律の規定に基づく船舶の設備等に関する技術上の基準等に関する省令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8621 (`360AC0000000065` 基盤技術研究円滑化法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8622 (`361AC0000000066` 外国弁護士による法律事務の取扱い等に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8623 (`362AC0000000062` 民間都市開発の推進に関する特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8624 (`402AC0000000030` 工業所有権に関する手続等の特例に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8625 (`402M50000800026` 船員の雇用の促進に関する特別措置法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8626 (`403M50400000004` 暴力団員による不当な行為の防止等に関する法律施行規則 → 3 dst)**: accept **24**; strictly hold **1** (`JP261214-477573` ec204).
- **8627 (`404AC0000000051` 計量法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8628 (`405M50000002009` 絶滅のおそれのある野生動植物の種の保存に関する法律施行規則 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8629 (`405M50000040022` 特定有価証券の内容等の開示に関する内閣府令 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8630 (`405M50000800003` 国際観光ホテル整備法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8631 (`406CO0000000413` 不動産特定共同事業法施行令 → 1 dst)**: accept **14**; strictly hold **0** (none).
- **8632 (`406M50000100063` 中国残留邦人等の円滑な帰国の促進並びに永住帰国した中国残留邦人等及び特定配偶者の自立の支援に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8633 (`407M50000100033` 原子爆弾被爆者に対する援護に関する法律施行規則 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8634 (`407M50000402002` 特定国際種事業に係る届出及び特別国際種事業に係る登録等に関する省令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8635 (`407M50004000028` 建築物の耐震改修の促進に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8636 (`408M50000040005` 保険業法施行規則 → 2 dst)**: accept **92**; strictly hold **1** (`JP261214-522629` ec206).
- **8637 (`409M50000400023` 高圧ガス保安法に基づく指定試験機関等に関する省令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8638 (`410AC0000000137` 一般会計における債務の承継等に伴い必要な財源の確保に係る特別措置に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8639 (`410M50000002038` 防衛省が行う飛行場及びその施設の設置又は変更の事業に係る計画段階配慮事項に係る調査、予測及び評価に関する指針、環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針、環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8640 (`410M50000040003` 日本銀行法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8641 (`410M50000800066` 装置型式指定規則 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8642 (`410M50004000010` 道路事業に係る環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針、環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **17**; strictly hold **0** (none).
- **8643 (`411M50000008002` 在外選挙執行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8644 (`412AC0000000127` 公共工事の入札及び契約の適正化の促進に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8645 (`412CO0000000261` 防衛人事審議会令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8646 (`412CO0000000278` 国税審議会令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8647 (`412M50001000064` 第一種指定電気通信設備接続料規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8648 (`412M50400000013` 通信傍受規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8649 (`413AC0000000093` 農林中央金庫法 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8650 (`413M60000042010` 銀行等保有株式取得機構に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8651 (`413M60000800021` 地方整備局組織規則 → 0 dst)**: accept **0**; strictly hold **2** (`JP261214-602034` ec206, `JP261214-602086` ec206).
- **8652 (`414AC0000000053` 土壌汚染対策法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8653 (`414AC0000000147` 独立行政法人中小企業基盤整備機構法 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8654 (`414CO0000000102` 沖縄振興特別措置法施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8655 (`414M60000012005` 社債、株式等の振替に関する命令 → 3 dst)**: accept **7**; strictly hold **0** (none).
- **8656 (`414M60000100022` 確定給付企業年金法施行規則 → 1 dst)**: accept **11**; strictly hold **0** (none).
- **8657 (`414M60000100127` 身体障害者補助犬法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8658 (`414M60000800116` マンションの再生等の円滑化に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8659 (`414M60001000028` 鳥獣の保護及び管理並びに狩猟の適正化に関する法律施行規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8660 (`415AC0000000040` 法科大学院への裁判官及び検察官その他の一般職の国家公務員の派遣に関する法律 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8661 (`415CO0000000343` 独立行政法人農業者年金基金法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8662 (`415M60000080057` 国立大学法人法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8663 (`416AC0000000059` 市町村の合併の特例に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8664 (`416AC0000000105` 年金積立金管理運用独立行政法人法 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8665 (`416CO0000000275` 武力攻撃事態等における国民の保護のための措置に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8666 (`416M60000100051` 独立行政法人医薬品医療機器総合機構法施行規則 → 3 dst)**: accept **9**; strictly hold **0** (none).
- **8667 (`416M60000440002` 独立行政法人中小企業基盤整備機構の産業基盤整備業務に係る業務運営、財務及び会計に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8668 (`417AC0000000100` 日本郵便株式会社法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8669 (`417M60000010029` 農業用動産抵当登記規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8670 (`417M60000200034` 動物用医療機器の製造販売後の調査及び試験の実施の基準に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8671 (`417M60000600003` 商品先物取引法施行規則 → 3 dst)**: accept **15**; strictly hold **0** (none).
- **8672 (`418M60000100019` 障害者の日常生活及び社会生活を総合的に支援するための法律施行規則 → 1 dst)**: accept **9**; strictly hold **10** (`JP261214-698367` ec206, `JP261214-698368` ec206, `JP261214-699280` ec192b, `JP261214-699281` ec192b, `JP261214-699327` ec192b, `JP261214-699328` ec192b, `JP261214-699335` ec192b, `JP261214-699336` ec192b, `JP261214-699373` ec192b, `JP261214-699374` ec192b).
- **8673 (`418M60000100035` 指定介護予防サービス等の事業の人員、設備及び運営並びに指定介護予防サービス等に係る介護予防のための効果的な支援の方法に関する基準 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8674 (`418M60000800114` 高齢者、障害者等が円滑に利用できるようにするために誘導すべき建築物特定施設の構造及び配置に関する基準を定める省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8675 (`418M60001C00001` 特定特殊自動車排出ガスの規制等に関する法律施行規則 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8676 (`419AC1000000051` 日本国憲法の改正手続に関する法律 → 1 dst)**: accept **17**; strictly hold **0** (none).
- **8677 (`419CO0000000373` 消費生活協同組合法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8678 (`419M60000002082` 公認会計士法の規定による課徴金に関する内閣府令 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8679 (`419M60000008037` 日本郵便株式会社法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8680 (`419M60000840001` 独立行政法人住宅金融支援機構に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8681 (`420CO0000000143` 株式会社日本政策金融公庫法施行令 → 2 dst)**: accept **3**; strictly hold **0** (none).
- **8682 (`420M60000440001` 経済産業省・財務省関係株式会社商工組合中央金庫法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8683 (`420M60000442001` 経済産業省・財務省・内閣府関係株式会社商工組合中央金庫法施行規則 → 2 dst)**: accept **13**; strictly hold **0** (none).
- **8684 (`421AC1000000040` 公共サービス基本法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8685 (`421RJNJ11010000` 人事院規則一一―一〇（職員の降給） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8686 (`423AC0000000039` 株式会社国際協力銀行法 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8687 (`423AC0100000113` 株式会社東日本大震災事業者再生支援機構法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8688 (`423CO0000000112` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行令 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8689 (`423M60000008095` 有線一般放送の品質に関する技術基準を定める省令 → 0 dst)**: accept **0**; strictly hold **7** (`JP261214-768732` ec204, `JP261214-768735` ec204, `JP261214-768738` ec204, `JP261214-768739` ec204, `JP261214-768741` ec204, `JP261214-768743` ec204, `JP261214-768745` ec204).
- **8690 (`423M60000800099` 津波防災地域づくりに関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8691 (`423M60001000033` 平成二十三年三月十一日に発生した東北地方太平洋沖地震に伴う原子力発電所の事故により放出された放射性物質による環境の汚染への対処に関する特別措置法施行規則 → 1 dst)**: accept **7**; strictly hold **1** (`JP261214-773331` ec204).
- **8692 (`423M60001F9A001` 認可特定保険業者等に関する命令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8693 (`424AC0000000025` 福島復興再生特別措置法 → 5 dst)**: accept **16**; strictly hold **0** (none).
- **8694 (`424M60000400069` 原子力発電工作物の保安に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8695 (`426AC1000000127` 空家等対策の推進に関する特別措置法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8696 (`426CO0000000099` 国家戦略特別区域法施行令 → 0 dst)**: accept **0**; strictly hold **1** (`JP261214-795537` ec192b).
- **8697 (`427AC0000000034` 平成三十一年ラグビーワールドカップ大会特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8698 (`427CO0000000391` 行政不服審査法施行令 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8699 (`428CO0000000008` 建築物のエネルギー消費性能の向上等に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8700 (`428M60000008007` 地方自治法第二百五十五条の五第一項の規定による自治紛争処理委員の審理等の手続に関する省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8701 (`429M60000180003` 公認心理師法施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8702 (`429M60000E00001` 合法伐採木材等の流通及び利用の促進に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8703 (`430AC0000000016` 国際観光旅客税法 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8704 (`430M60001FCA001` 産業競争力強化法施行規則 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8705 (`501M60001F8A002` 役務に係る日本産業規格への適合性の認証に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8706 (`503M60004000003` デジタル庁の所管する法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8707 (`504AC0000000043` 経済施策を一体的に講ずることによる安全保障の確保の推進に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8708 (`504CO0000000352` 地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律施行令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8709 (`504M60001400001` プラスチックに係る資源循環の促進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8710 (`505M60000080039` 日本語教育の適正かつ確実な実施を図るための日本語教育機関の認定等に関する法律施行規則 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8711 (`506AC0000000018` 地域における生物の多様性の増進のための活動の促進等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8712 (`506M60000100140` 大麻草の栽培の規制に関する法律施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8713 (`507CO0000000003` 資源循環の促進のための再資源化事業等の高度化に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8714 (`508CO0000000351` 地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律施行令 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8715 (`508M60000002050` 電子決済手段・暗号資産サービス仲介業者に関する内閣府令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8716 (`508M60000400080` 地域経済牽引事業の促進による地域の成長発展の基盤強化に関する法律第十二条の四に規定する承認地域経済牽引事業用地整備に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,021** unique IDs (`W354-01`: 186, `W354-02`: 18, `W354-03`: 464, `W354-04`: 245, `W354-05`: 9, `W354-06`: 99; layers: `MainProvision`: 1,019, original `SupplProvision`: 2 [`288277`, `544136`]).
- Table cells: 200 table-pocket rows + 1 other rows inside a table cell (located from the pinned XML).
- Partitions: 171, of which 168 adopt at least one row; 8651, 8689 and 8696 adopt none.
- `pending354.tsv` / `open354.bin`: **95,031** (`pending353` 96,052 minus 1,021).
- `round354.bin`: **193,138** rows (`存在` 183,721 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v1 rows 186,566, Schema v2 rows 6,572 (byte-unchanged).
- Conservation: 193,138 + 95,031 = 288,169 (`11476` is in both ledgers), proved in Lean together with the 92 citations that must stay open.

## Editions and verification

All 239 current editions record the API XML SHA-256 and the legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). Every source and anchor article is read from both and must agree. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round354.lean` (`31,235,905` B; theorems `house` 1, `ledger` 3, `section` 1, `structure` 47, `vnode` 11, `vnode_skipped_absent` 11, `vnode_skipped_item_not_needed` 3, `xml` 8) twice, independently, with exit code 0 (`Run 1: 13.9871s`, `Run 2: 14.0649s`).
