# Round 356 formal integration

[前次の未確定スナップショット](../../data/open355.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/a22a9973a358e9539a50acce9dcdc5ba49ea117e/data/round356.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/a22a9973a358e9539a50acce9dcdc5ba49ea117e/data/open356.bin)

Formal Lean 4.12.0 proof verified (`Round356.lean` SHA-256 `1319a780ff210ee639106388049dd2be194543ca71cefd31c03a2523c2d22cf7`, `round356.bin` SHA-256 `5fecb0935abd9b9b34aaf7a03883e2c3a0819520a47c7411843c2e360bc69b18`, `open356.bin` SHA-256 `43655017864af2e275117e8b7bc314fc03d48fb6d1d227652a9b38c1d2fc15e0`, `round356heads.bin` SHA-256 `f8c04708037202deb83bb6719334e56357b2cf6d1497376264a230cde10a1dc7`, two independent runs, exit code 0). Parent inputs match the published R355 state (`pending355.tsv` `fc6d43822d85b4c654968716b38155707ad84e00f152f35dae52b0bebe3f5278`, `open355.bin` `7d3e12fdebffb1541196405f62d8e6b774577353cf7a4249c573fab25a293430`, `round355.bin` `4d9ff3b9d027479de47fa2d8dd6969e95e42f0146bb782cd8e6c1fc014516954`).

Round 356 publishes the tenth wave **`P6M10`** of **Phase 6A**: **1,043** Schema v1 citations confirmed from primary sources, from 171 source laws to 214 destination laws on 233 catalogue current revisions (810 same-law + 233 cross-law; MainProvision 1,039 + original SupplProvision 4; 31 rows from sentences past the former 400-character limit). The cumulative ledger grows to **194,155 rows** and **94,014** citations remain unconfirmed (below 95,000 for the first time). Pockets: 393 `P6_K4b_PROSE_AND_LONG_V1`, 379 `P6_K4a_PAREN_V1`, 98 `P6_K2b_TABLE_NONYOMI_V1`, 90 `P6_K1_INLAW_ABBREV_V1`, 65 `P6_K2a_TABLE_YOMI_V1`, 14 `P6_K3_BUNGO_V1`, 4 `P6_K6_ORIG_SUPPL`. Every row of `round355.bin` is byte-unchanged, and the 71 references withdrawn in Rounds 351, 353 and 355 remain unconfirmed.

## Citations held in this round

The wave contains 1,048 citations. Both tracks hold the same **5**, and each hold was re-proved from the API XML and the legacy XML separately (`upstream_bundle.held_proof` in the manifest). All 5 were already held when the wave was prepared; the review of all 1,048 rows for this round found no further defect.

- **1 row, `FG1`** (`094616`): 「同法」 refers to the nearest law named before it, 法人税法, not to 地方税法.
- **1 row, `ec192a`** (`423406`): the phrase that the 読替表 replaces (「第二条第十一項」) stands in paragraph 7 of 銀行法第53条, not in the cited paragraph 6.
- **2 rows, `ec192b`** (`423298`, `423303`): the phrase that the 読替表 replaces does not occur anywhere in 銀行法施行令第4条の2の2 of the current edition.
- **1 row, `ec206`** (`602109`): the defined term stands in item 17 of the same article, not in the cited item 15.

No replacement destination is asserted for any held row.

## Decisions

- **8717 (`138AC0000000054` 工場抵当法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8718 (`306M10000010022` 抵当証券法施行細則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8719 (`318AC0000000043` 金融機関の信託業務の兼営等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8720 (`321IO0000000501` 企業再建整備法施行令 → 1 dst)**: accept **15**; strictly hold **0** (none).
- **8721 (`322AC0000000026` 学校教育法 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8722 (`323AC0000000080` 減額社債に対する措置等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8723 (`323AC1000000186` 消防法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8724 (`323CO0000000122` 最高裁判所裁判官国民審査法施行令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8725 (`323CO0000000246` 国有財産法施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8726 (`324AC0000000195` 土地改良法 → 1 dst)**: accept **15**; strictly hold **0** (none).
- **8727 (`324M50000400064` 輸出貿易管理規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8728 (`324M50004000014` 建設業法施行規則 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8729 (`325AC0100000123` 精神保健及び精神障害者福祉に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8730 (`325CO0000000245` 地方税法施行令 → 5 dst)**: accept **78**; strictly hold **1** (`JP261214-094616` FG1).
- **8731 (`325CO0000000252` ドイツ財産管理令 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8732 (`325CO0000000338` 建築基準法施行令 → 3 dst)**: accept **55**; strictly hold **0** (none).
- **8733 (`325M50000800055` 水路業務法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8734 (`326AC0000000185` 道路運送車両法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8735 (`326CO0000000107` 公共土木施設災害復旧事業費国庫負担法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8736 (`326M50000800075` 道路運送法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8737 (`326M50010000032` 農産物検査法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8738 (`327M50000100016` 戦傷病者戦没者遺族等援護法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8739 (`327M50000800056` 航空法施行規則 → 1 dst)**: accept **44**; strictly hold **0** (none).
- **8740 (`327M50010000079` 農地法施行規則 → 2 dst)**: accept **17**; strictly hold **0** (none).
- **8741 (`328CO0000000242` 職業安定法施行令 → 3 dst)**: accept **6**; strictly hold **0** (none).
- **8742 (`328RJNJ09007000` 人事院規則九―七（俸給等の支給） → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8743 (`329AC0000000195` 出資の受入れ、預り金及び金利等の取締りに関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8744 (`330AC0000000097` 自動車損害賠償保障法 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8745 (`330M50000080024` 博物館法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8746 (`330M50002000022` 労働者災害補償保険法施行規則 → 2 dst)**: accept **13**; strictly hold **0** (none).
- **8747 (`331AC0000000007` 道路整備特別措置法 → 3 dst)**: accept **19**; strictly hold **0** (none).
- **8748 (`331M50000800076` 船舶復原性規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8749 (`332AC1000000162` 内航海運組合法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8750 (`332M50000002005` 消防団員等公務災害補償等責任共済等に関する法律施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8751 (`332M50000040012` 財務諸表等の監査証明に関する内閣府令 → 2 dst)**: accept **10**; strictly hold **0** (none).
- **8752 (`332M50000100015` 保険医療機関及び保険医療養担当規則 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8753 (`333AC1000000076` 臨床検査技師等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8754 (`333CO0000000043` 中小企業等協同組合法施行令 → 3 dst)**: accept **5**; strictly hold **0** (none).
- **8755 (`333CO0000000185` 社会福祉法施行令 → 2 dst)**: accept **7**; strictly hold **0** (none).
- **8756 (`334AC0000000141` 国民年金法 → 2 dst)**: accept **11**; strictly hold **0** (none).
- **8757 (`334CO0000000329` 国税徴収法施行令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8758 (`334M50010540001` 小売商業調整特別措置法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8759 (`335AC0000000105` 道路交通法 → 1 dst)**: accept **31**; strictly hold **0** (none).
- **8760 (`335CO0000000292` 障害者の雇用の促進等に関する法律施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8761 (`337AC0000000134` 不当景品類及び不当表示防止法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8762 (`337AC0000000150` 激甚災害に対処するための特別の財政援助等に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8763 (`339AC0000000106` 大規模な公有水面の埋立てに伴う村の設置に係る地方自治法等の特例に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8764 (`339CO0000000029` 組合等登記令 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8765 (`340M50010000043` 砂糖及びでん粉の価格調整に関する法律施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8766 (`341AC0000000126` 入会林野等に係る権利関係の近代化の助長に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8767 (`341AC0000000132` 労働施策の総合的な推進並びに労働者の雇用の安定及び職業生活の充実等に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8768 (`342AC0000000149` 液化石油ガスの保安の確保及び取引の適正化に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8769 (`344AC0000000038` 都市再開発法 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8770 (`344CO0000000158` 都市計画法施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8771 (`345AC0000000075` タクシー業務適正化特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8772 (`345AC0000000137` 廃棄物の処理及び清掃に関する法律 → 1 dst)**: accept **13**; strictly hold **0** (none).
- **8773 (`345M50000800007` 自動車登録規則 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8774 (`346M50000040028` 預金保険法施行規則 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8775 (`346M50001000002` 有線電気通信設備令施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8776 (`346M50010D40003` 特定工場における公害防止組織の整備に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8777 (`347M50000008026` 航空機燃料譲与税法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8778 (`348M50000800050` 船舶等型式承認規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8779 (`349M50000002060` 公害健康被害の補償等に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8780 (`349M50004000001` 都市緑地法施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8781 (`350AC0000000095` 船舶油濁等損害賠償保障法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8782 (`350M50002000020` 作業環境測定法施行規則 → 1 dst)**: accept **24**; strictly hold **0** (none).
- **8783 (`352AC0000000040` 沖縄県の区域内における位置境界不明地域内の各筆の土地の位置境界の明確化等に関する特別措置法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8784 (`352M50000800033` 放射性同位元素等車両運搬規則 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8785 (`353M50000400034` 特許協力条約に基づく国際出願等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8786 (`355CO0000000260` 外国為替令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8787 (`356M50000010054` 出入国管理及び難民認定法施行規則 → 2 dst)**: accept **12**; strictly hold **0** (none).
- **8788 (`357CO0000000042` 長期信用銀行法施行令 → 1 dst)**: accept **3**; strictly hold **3** (`JP261214-423298` ec192b, `JP261214-423303` ec192b, `JP261214-423406` ec192a).
- **8789 (`357M50000040010` 銀行法施行規則 → 2 dst)**: accept **36**; strictly hold **0** (none).
- **8790 (`357M50002040001` 労働金庫法施行規則 → 1 dst)**: accept **26**; strictly hold **0** (none).
- **8791 (`358M50000040040` 貸金業法施行規則 → 2 dst)**: accept **22**; strictly hold **0** (none).
- **8792 (`358M50000800040` 海洋汚染等及び海上災害の防止に関する法律の規定に基づく事業場の認定に関する規則 → 1 dst)**: accept **5**; strictly hold **0** (none).
- **8793 (`358M50004000017` 浄化槽法附則第十条第一項の型式の認定に関する省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8794 (`360M50000002007` 湖沼水質保全特別措置法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8795 (`362CO0000000291` 日本電信電話株式会社の株式の売払収入の活用による社会資本の整備の促進に関する特別措置法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8796 (`402AC0000000044` 市民農園整備促進法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8797 (`402M50000100058` 国民年金基金規則 → 3 dst)**: accept **20**; strictly hold **0** (none).
- **8798 (`403AC0000000066` 商品投資に係る事業の規制に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8799 (`403M50400000005` 暴力団員による不当な行為の防止等に関する法律の規定に基づく意見聴取の実施に関する規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8800 (`404AC0000000075` 絶滅のおそれのある野生動植物の種の保存に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8801 (`405M50000400069` 計量法施行規則 → 3 dst)**: accept **5**; strictly hold **0** (none).
- **8802 (`405M50004000006` 都市開発資金の貸付けに関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8803 (`407AC0000000043` 被災区分所有建物の再建等に関する特別措置法 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8804 (`408AC0000000093` 特定住宅金融専門会社の債権債務の処理の促進等に関する特別措置法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8805 (`408CO0000000018` 中国残留邦人等の円滑な帰国の促進並びに永住帰国した中国残留邦人等及び特定配偶者の自立の支援に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8806 (`409M50000200075` 動物用医薬品の臨床試験の実施の基準に関する省令 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8807 (`410AC0000000114` 感染症の予防及び感染症の患者に対する医療に関する法律 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8808 (`410AC0000000117` 地球温暖化対策の推進に関する法律 → 1 dst)**: accept **10**; strictly hold **0** (none).
- **8809 (`410M50000010039` 動産・債権譲渡登記規則 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8810 (`410M50000040043` 電子計算機を使用して作成する国税関係帳簿書類の保存方法等の特例に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8811 (`410M50000040125` 投資者保護基金に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8812 (`410M50004000013` 土地区画整理事業に係る環境影響評価の項目並びに当該項目に係る調査、予測及び評価を合理的に行うための手法を選定するための指針、環境の保全のための措置に関する指針等を定める省令 → 1 dst)**: accept **17**; strictly hold **0** (none).
- **8813 (`411M50000042031` 金融業者の貸付業務のための社債の発行等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8814 (`412AC0000000116` 食品循環資源の再生利用等の促進に関する法律 → 1 dst)**: accept **12**; strictly hold **0** (none).
- **8815 (`412AC1000000082` 児童虐待の防止等に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8816 (`412CO0000000263` 金融審議会令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8817 (`412M50004000020` 住宅の品質確保の促進等に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8818 (`412M50400000019` ストーカー行為等の規制等に関する法律の規定に基づく意見の聴取の実施に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8819 (`413AC0000000026` 高齢者の居住の安定確保に関する法律 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8820 (`413CO0000000248` 確定拠出年金法施行令 → 2 dst)**: accept **8**; strictly hold **0** (none).
- **8821 (`413M60000080036` 国立研究開発法人物質・材料研究機構に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8822 (`413M60000800022` 北海道開発局組織規則 → 1 dst)**: accept **1**; strictly hold **1** (`JP261214-602109` ec206).
- **8823 (`414AC0000000094` 独立行政法人エネルギー・金属鉱物資源機構法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8824 (`414M60000002076` 金融商品取引清算機関等に関する内閣府令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8825 (`414M60000100170` 北朝鮮当局によって拉致された被害者等の支援に関する法律に基づく国民年金の特例に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8826 (`415AC0000000100` 独立行政法人都市再生機構法 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8827 (`415AC0000000112` 国立大学法人法 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8828 (`415CO0000000364` 国立研究開発法人新エネルギー・産業技術総合開発機構法施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8829 (`415CO0000000478` 国立大学法人法施行令 → 4 dst)**: accept **7**; strictly hold **0** (none).
- **8830 (`415M60000002013` 内閣府の所管する金融関連法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8831 (`415M60000040007` 税関関係法令に係る情報通信技術を活用した行政の推進等に関する省令 → 2 dst)**: accept **6**; strictly hold **0** (none).
- **8832 (`415M60000200021` 農林水産省関係法令に係る情報通信技術を活用した行政の推進等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8833 (`416AC0000000099` 高速道路株式会社法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8834 (`416AC0000000114` 武力攻撃事態等における特定公共施設等の利用に関する法律 → 2 dst)**: accept **11**; strictly hold **0** (none).
- **8835 (`416AC0000000117` 武力攻撃事態及び存立危機事態における捕虜等の取扱いに関する法律 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8836 (`416CO0000000310` 心神喪失等の状態で重大な他害行為を行った者の医療及び観察等に関する法律施行令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8837 (`416M60000800064` 特定都市河川浸水被害対策法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8838 (`417CO0000000011` 船舶登記令 → 1 dst)**: accept **9**; strictly hold **0** (none).
- **8839 (`417CO0000000289` 玉軸受等に対して課する報復関税に関する政令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8840 (`417M60000100038` 医療機器の製造販売後の調査及び試験の実施の基準に関する省令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8841 (`417M60000F40003` 中小企業団体の組織に関する法律に係る民間事業者等が行う書面の保存等における情報通信の技術の利用に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8842 (`418M60000100036` 指定地域密着型介護予防サービスの事業の人員、設備及び運営並びに指定地域密着型介護予防サービスに係る介護予防のための効果的な支援の方法に関する基準 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8843 (`418M60001000003` 環境省関係石綿による健康被害の救済に関する法律施行規則 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8844 (`419AC0000000057` 株式会社日本政策金融公庫法 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8845 (`419M60000002052` 金融商品取引業等に関する内閣府令 → 2 dst)**: accept **72**; strictly hold **0** (none).
- **8846 (`419M60000002081` 公認会計士法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8847 (`419M60000080036` 有価証券発行学校法人の財務諸表の用語、様式及び作成方法に関する規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8848 (`419M60400000009` 犯罪による収益の移転防止に関する法律の規定に基づく事務の実施に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8849 (`420AC0000000033` 中小企業における経営の承継の円滑化に関する法律 → 2 dst)**: accept **5**; strictly hold **0** (none).
- **8850 (`420CO0000000390` 行政執行法人の役員の退職管理に関する政令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8851 (`420M60000400023` 核燃料物質又は核燃料物質によって汚染された物の第一種廃棄物埋設の事業に関する規則 → 2 dst)**: accept **19**; strictly hold **0** (none).
- **8852 (`420M60400000004` 被疑者取調べ適正化のための監督に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8853 (`421M60000008029` 国家公務員退職手当法の規定に基づく意見の聴取の手続に関する規則 → 2 dst)**: accept **2**; strictly hold **0** (none).
- **8854 (`422AC0000000038` エネルギー環境適合製品の開発及び製造を行う事業の促進に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8855 (`422M60000002004` 資金移動業者に関する内閣府令 → 2 dst)**: accept **17**; strictly hold **0** (none).
- **8856 (`423AC1000000078` スポーツ基本法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8857 (`423M60000100093` 職業訓練の実施等による特定求職者の就職の支援に関する法律施行規則 → 1 dst)**: accept **6**; strictly hold **0** (none).
- **8858 (`424AC0000000031` 新型インフルエンザ等対策特別措置法 → 3 dst)**: accept **3**; strictly hold **0** (none).
- **8859 (`424AC0000000065` 子ども・子育て支援法 → 1 dst)**: accept **8**; strictly hold **0** (none).
- **8860 (`424AC0000000084` 都市の低炭素化の促進に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8861 (`424M60000480002` 原子力災害対策特別措置法に基づき原子力防災管理者が通報すべき事象等に関する規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8862 (`424M60001E80002` 環境教育等による環境保全の取組の促進に関する法律施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8863 (`425AC0000000055` 大規模災害からの復興に関する法律 → 1 dst)**: accept **7**; strictly hold **0** (none).
- **8864 (`426CO0000000155` 行政手続における特定の個人を識別するための番号の利用等に関する法律施行令 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8865 (`426M60000008085` 行政手続における特定の個人を識別するための番号の利用等に関する法律に規定する個人番号、個人番号カード、特定個人情報の提供等に関する命令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8866 (`427AC0000000035` 株式会社海外通信・放送・郵便事業支援機構法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8867 (`428M60000008005` 行政不服審査法施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8868 (`428M60000048005` 外国居住者等の所得に対する相互主義による所得税等の非課税等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8869 (`428M60000110003` 外国人の技能実習の適正な実施及び技能実習生の保護に関する法律施行規則 → 2 dst)**: accept **4**; strictly hold **0** (none).
- **8870 (`429M60000800063` 住宅確保要配慮者に対する賃貸住宅の供給の促進に関する法律施行規則 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8871 (`430AC0000000035` 森林経営管理法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8872 (`430AC0000000037` 地域における大学の振興及び若者の雇用機会の創出による若者の修学及び就業の促進に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8873 (`430CO0000000364` 年金生活者支援給付金の支給に関する法律施行令 → 2 dst)**: accept **13**; strictly hold **0** (none).
- **8874 (`502AC0000000032` 地域における一般乗合旅客自動車運送事業及び銀行業に係る基盤的なサービスの提供の維持を図るための私的独占の禁止及び公正取引の確保に関する法律の特例に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8875 (`503M60000A00006` 畜舎等の建築等及び利用の特例に関する法律施行規則 → 4 dst)**: accept **15**; strictly hold **0** (none).
- **8876 (`503M60004000010` 公的給付の支給等の迅速かつ確実な実施のための預貯金口座の登録等に関する法律施行規則 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8877 (`504M60000F42001` プラスチックに係る資源循環の促進等に関する法律に基づく設計認定及び指定調査機関に関する命令 → 1 dst)**: accept **3**; strictly hold **0** (none).
- **8878 (`505AC0000000067` 性的な姿態を撮影する行為等の処罰及び押収物に記録された性的な姿態の影像に係る電磁的記録の消去等に関する法律 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8879 (`505AC1000000065` 共生社会の実現を推進するための認知症基本法 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8880 (`506AC0000000038` 二酸化炭素の貯留事業に関する法律 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8881 (`506M60000400069` 脱炭素成長型経済構造への円滑な移行のための低炭素水素等の供給及び利用の促進に関する法律施行規則 → 1 dst)**: accept **4**; strictly hold **0** (none).
- **8882 (`506M60004008009` 行政手続における特定の個人を識別するための番号の利用等に関する法律第十九条第八号に基づく利用特定個人情報の提供に関する命令 → 3 dst)**: accept **7**; strictly hold **0** (none).
- **8883 (`507M60000002001` 乳児等通園支援事業の設備及び運営に関する基準 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8884 (`508M60000400050` 二酸化炭素の貯留事業に関する法律施行規則 → 2 dst)**: accept **9**; strictly hold **0** (none).
- **8885 (`508M60000400058` 円滑な事業再生を図るための事業者の金融機関等に対する債務の調整の手続等に関する法律施行規則 → 1 dst)**: accept **2**; strictly hold **0** (none).
- **8886 (`508M60001400007` 海域の貯留層における貯留事業に係る貯留事業実施計画等に関する省令 → 1 dst)**: accept **1**; strictly hold **0** (none).
- **8887 (`508M60001740001` 資源の有効な利用の促進に関する法律に基づく設計認定及び指定調査機関に関する省令 → 1 dst)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **1,043** unique IDs (`W356-01`: 150, `W356-02`: 15, `W356-03`: 497, `W356-04`: 260, `W356-05`: 25, `W356-06`: 96; layers: `MainProvision`: 1,039, original `SupplProvision`: 4 [`597007`, `709038`, `709039`, `751452`]).
- Table cells: 163 table-pocket rows + 1 other rows inside a table cell (located from the pinned XML).
- Partitions: 171, all of which adopt at least one row (holds in 8730, 8788 and 8822).
- `pending356.tsv` / `open356.bin`: **94,014** (`pending355` 95,057 minus 1,043).
- `round356.bin`: **194,155** rows (`存在` 184,738 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]); Schema v1 rows 187,583, Schema v2 rows 6,572 (byte-unchanged).
- Conservation: 194,155 + 94,014 = 288,169 (`11476` is in both ledgers), proved in Lean together with the 123 citations that must stay open and the tracking of the 260,046-ID cohort (`523505`, withdrawn in Round 355, is the only open ID outside it).

## Editions and verification

All 233 current editions record the API XML SHA-256 and the legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true` for all). Every source and anchor article is read from both and must agree. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round356.lean` (`33,175,770` B; theorems `house` 1, `ledger` 4, `section` 1, `structure` 48, `vnode` 11, `vnode_skipped_absent` 11, `vnode_skipped_item_not_needed` 3, `xml` 8) twice, independently, with exit code 0 (`Run 1: 19.5121s`, `Run 2: 18.6732s`).
