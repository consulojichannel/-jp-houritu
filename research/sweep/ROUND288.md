# Round 288 formal integration

[前次の未確定スナップショット](../../data/open287.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/round288.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/ee766d8da72d85f7c5f02877444371cc51c37444/data/open288.bin)

Formal Lean 4.12.0 proof verified (`Round288.lean` SHA-256 `e164c0c00b63e8e5594612dabf799a5711db9189babae54623ba1320481dcf12`, `round288.bin` SHA-256 `aff57272677fc7cc71c42343621ab690f08fbca64e43843baac1e633e74a6e41`, `open288.bin` SHA-256 `803cb7221da2134d11687e1aefc6ebdae63a56fe2f3e9a740f6f9765c7b1cec1`, `round288heads.bin` SHA-256 `7c0af8b08dbea7e25dcf149ecb438b82708a951c4f8bb3823479d0a19002e15d`, independent 2-run exit code 0). Parent inputs match R287 published state (`pending287.tsv` `3b873363d3e5e0425e2840c952d5906c4eb95fb93e05f651f238f69836f10035`, `open287.bin` `40ff19a300ae737441b43021b55189aa8027c2b9783a68f974d9c68126f0a1da`, `round287.bin` `b609ac8d32583c41f8fbc7b26d52422cafec8a4d738bed77f3c4c9a89049a91e`). Wave 288 integrates 264 unconditional primary-source confirmed citations across 111 formal designs (`design805.md`–`design915.md`, incl. 19 zero-confirmed audit-only designs `design814/816/832/833/837/838/846/847/852/859/867/869/870/872/873/878/882/891/896.md`; 92 adopting source laws -> 120 adopted destination laws within 241 union pinned current revisions; MainProvision 263 + original SupplProvision 1 [`JP261214-227606`, `332M50000100016:3` -> `351M50000100036:S:3_5`]): 219 `ch2_conj_chain_explicit`, 16 `ch3_same_sent_douhou`, 13 `ch6_pinned_official_title_conj`, 9 `ch3_same_sent_douhou_conj`, 3 `ch5_ctx_def_abbrev`, 2 `ch3b_same_sent_pinned_title_douhou`, 1 `ch4_same_sent_inline_abbrev_conj`, and 1 `self_prose_contextual_verified`. Strictly held 29 citations (11 `enclosing_conditional_paren`, 6 `ec18_reversion_or_transitional_source`, 5 `trailing_paren_restriction`, 4 `ec26_sibling_or_script_hazard`, 1 `clause_tail_limiting_paren`, 1 `malformed_consecutive_subunits`, 1 `ec19_closed_paren_valley`) remain `未確定` in `pending288.tsv` and `open288.bin` without guessing or exclusion. One hundred sixty-three newly required Wave 288 revision probes (incl. new `S:27` on `334AC0000000127_20260521_504AC0000000048`) and 61 extended existing revision probes (preserving all 33 prior `S:` probes incl. `S:3_5` on `351M50000100036_20240401_506M60000102011`) were registered in `egov_v2/future_wave_preflight.py` (total 638 revisions, 34 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 288 preflight (`preflight_ready`, 241 edition pins, 241/241 `common_body_projections` incl. 9 `S:` probes, `fixture-wave288` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 444/444 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **805 (`141IO0000000191` 水害予防組合職員賠償責任及身元保証令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **806 (`315M10000100005` 船員保険法施行規則 → 6 dst laws)**: accept **4**; strictly hold **4** (`ec26_sibling_or_script_hazard` 4).
- **807 (`321IO0000000478` 労働関係調整法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **808 (`321IO0000000558` 予算決算及び会計令臨時特例 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **809 (`322AC0000000185` 農業保険法 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **810 (`322M4000094A001` 災害救助法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **811 (`322M40010B72004` 昭和二十二年総理庁令、大蔵省令、外務省令、商工省令、運輸省令、農林省令、厚生省令、司法省令第四号（閉鎖機関の債務の弁済等に関する命令） → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **812 (`323AC0000000131` 刑事訴訟法 → 4 dst laws)**: accept **6**; strictly hold **0** (none).
- **813 (`323CO0000000267` 地方財政法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **814 (`324AC0000000213` 簡易郵便局法 → 1 dst laws) [AUDIT-ONLY] [SupplProvision]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **815 (`324CO0000000372` 検察官の職務を行う弁護士に給すべき手当の額を定める政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **816 (`324M50004000014` 建設業法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`malformed_consecutive_subunits` 1).
- **817 (`325AC0000000201` 建築基準法 → 5 dst laws)**: accept **7**; strictly hold **0** (none).
- **818 (`325AC0000000292` 鉱業等に係る土地利用の調整手続等に関する法律 → 2 dst laws)**: accept **8**; strictly hold **0** (none).
- **819 (`325CO0000000078` 身体障害者福祉法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **820 (`325CO0000000338` 建築基準法施行令 → 3 dst laws)**: accept **7**; strictly hold **0** (none).
- **821 (`325M50000800042` 造船法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **822 (`325M50004800001` 無軌条電車建設規則 → 1 dst laws)**: accept **6**; strictly hold **0** (none).
- **823 (`326AC0100000198` 投資信託及び投資法人に関する法律 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **824 (`326CO0000000216` 税理士法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **825 (`326M50000002049` 特別調達資金会計官及び特別調達資金出納命令官受入事務規程 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **826 (`326M50000100053` 検疫法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **827 (`326M50000800085` 自動車型式指定規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **828 (`326M50000800098` 港湾法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **829 (`327AC0000000195` 貸付信託法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **830 (`327RJNJ09013000` 人事院規則九―一三（休職者の給与） → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **831 (`328CO0000000257` 軌道法に規定する国土交通大臣の権限に属する事務で都道府県が処理するもの等を定める政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **832 (`328CO0000000410` 奄美群島の復帰に伴う厚生省関係法律の適用の経過措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **833 (`328CO0000000415` 奄美群島の復帰に伴う郵政省関係法令の適用の暫定措置等に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **834 (`328M50000100025` 医療施設調査規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **835 (`328M50000100026` 患者調査規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **836 (`329CO0000000051` 国税収納金整理資金に関する法律施行令 → 5 dst laws)**: accept **6**; strictly hold **1** (`trailing_paren_restriction` 1).
- **837 (`330AC0000000113` 地方揮発油譲与税法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **838 (`330CO0000000298` 奄美群島の復帰に伴う琉球政府等の職員の恩給等の特別措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **839 (`331CO0000000332` 海岸法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **840 (`331M50000002007` 地方揮発油譲与税法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **841 (`331M50000040085` 物品管理法施行規則 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **842 (`332CO0000000043` 租税特別措置法施行令 → 4 dst laws)**: accept **3**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **843 (`332M50000010027` 戸籍法附則第三条第一項の戸籍の改製に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **844 (`332M50000040051` 国の庁舎等の使用調整等に関する特別措置法施行細則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **845 (`332M50000100016` 保険薬局及び保険薬剤師療養担当規則 → 1 dst laws) [SupplProvision]**: accept **1**; strictly hold **0** (none).
- **846 (`333M50000002016` 銃砲刀剣類所持等取締法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`clause_tail_limiting_paren` 1).
- **847 (`333M50000002057` 地方公務員給与実態調査規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **848 (`334CO0000000184` 国民年金法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **849 (`334M50000040009` 米貨公債の発行に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **850 (`335M50000080011` 社会教育調査規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **851 (`335RJNJ09030000` 人事院規則九―三〇（特殊勤務手当） → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **852 (`336CO0000000405` 児童扶養手当法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **853 (`338AC0000000147` 中小企業支援法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **854 (`338CO0000000247` 老人福祉法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **855 (`338M50000100028` 老人福祉法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **856 (`339M50000100032` 母子及び父子並びに寡婦福祉法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **857 (`339M50001000016` 電波法による伝搬障害の防止に関する規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **858 (`340M50000400003` 日本電気計器検定所法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **859 (`340M50004000007` 河川法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **860 (`341M50000400055` 高圧ガス保安協会規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **861 (`341M50002000023` 労働施策の総合的な推進並びに労働者の雇用の安定及び職業生活の充実等に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **862 (`342CO0000000284` 公共用飛行場周辺における航空機騒音による障害の防止等に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **863 (`342M50000008027` 地方公務員災害補償法施行規則 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **864 (`342M50000040008` 公認会計士等登録規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **865 (`343AC0000000091` 観光施設財団抵当法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **866 (`344M50000002045` 防衛省職員給与施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **867 (`345AC0000000117` 国際機関等に派遣される一般職の国家公務員の処遇等に関する法律 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **868 (`345M50000040023` 国際復興開発銀行への加盟に伴う国債の発行等に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **869 (`347CO0000000103` 沖縄の復帰に伴う環境庁関係法令の適用の特別措置に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **870 (`347CO0000000106` 沖縄の復帰に伴う文部省関係法令の適用の特別措置等に関する政令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **871 (`347M50002000044` 労働安全衛生法及びこれに基づく命令に係る登録及び指定に関する省令 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **872 (`347M50010000030` 沖縄の復帰に伴う農林水産省令の適用の特別措置等に関する省令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec18_reversion_or_transitional_source` 1).
- **873 (`350CO0000000207` 特別児童扶養手当等の支給に関する法律施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **874 (`350M50000400072` 高圧ガス保安協会の財務及び会計に関する省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **875 (`352CO0000000199` 国家公務員共済組合及び国家公務員共済組合連合会が行う国家公務員等の財産形成事業に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **876 (`353AC1000000042` 成田国際空港の安全確保に関する緊急措置法 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **877 (`353CO0000000025` 地方公務員共済組合等が行う地方公務員等の財産形成事業に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **878 (`354M50000002038` 大規模地震対策特別措置法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **879 (`355CO0000000178` 農業振興地域の整備に関する法律等による不動産登記に関する政令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **880 (`355M50000D00001` 産業標準化法に基づく登録申請手数料の額の計算等に関する命令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **881 (`356CO0000000330` 広域臨海環境整備センター法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **882 (`356M50000010054` 出入国管理及び難民認定法施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **883 (`357M50000040016` 金融機関の信託業務の兼営等に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **884 (`357M50002040001` 労働金庫法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **885 (`358M50000040040` 貸金業法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **886 (`358M50400000001` 警備業の要件に関する規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **887 (`360AC0000000088` 労働者派遣事業の適正な運営の確保及び派遣労働者の保護等に関する法律 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **888 (`360CO0000000037` 湖沼水質保全特別措置法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **889 (`360CO0000000075` 電気通信事業法施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **890 (`360M50000002007` 湖沼水質保全特別措置法施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **891 (`360M50001000023` 日本電信電話株式会社等に関する法律施行規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`ec19_closed_paren_valley` 1).
- **892 (`362CO0000000335` 租税条約等の実施に伴う所得税法、法人税法及び地方税法の特例等に関する法律施行令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **893 (`362M50000100050` 社会福祉士介護福祉士養成施設指定規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **894 (`362M50000800017` 専用鉄道の施設の技術上の基準を定める省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **895 (`401M50000100034` 地域における医療及び介護の総合的な確保の促進に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **896 (`403AC0000000111` 裁判官の育児休業に関する法律 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **1** (`trailing_paren_restriction` 1).
- **897 (`403M50004000020` 建設業に属する事業を行う者の指定副産物に係る再生資源の利用の促進に関する判断の基準となるべき事項を定める省令 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **898 (`405M50000040010` 協同組合による金融事業に関する法律施行規則 → 1 dst laws)**: accept **1**; strictly hold **0** (none).
- **899 (`408M50000040005` 保険業法施行規則 → 5 dst laws)**: accept **6**; strictly hold **0** (none).
- **900 (`410AC0000000105` 資産の流動化に関する法律 → 5 dst laws)**: accept **8**; strictly hold **0** (none).
- **901 (`411AC1000000117` 民間資金等の活用による公共施設等の整備等の促進に関する法律 → 4 dst laws)**: accept **7**; strictly hold **0** (none).
- **902 (`414AC0000000066` 国際受刑者移送法 → 4 dst laws)**: accept **8**; strictly hold **0** (none).
- **903 (`417AC0000000050` 刑事収容施設及び被収容者等の処遇に関する法律 → 4 dst laws)**: accept **7**; strictly hold **0** (none).
- **904 (`417CO0000000091` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律関係手数料令 → 1 dst laws)**: accept **6**; strictly hold **1** (`trailing_paren_restriction` 1).
- **905 (`418AC0000000048` 一般社団法人及び一般財団法人に関する法律 → 5 dst laws)**: accept **7**; strictly hold **0** (none).
- **906 (`418M60000100019` 障害者の日常生活及び社会生活を総合的に支援するための法律施行規則 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **907 (`419CO0000000030` 独立行政法人住宅金融支援機構法施行令 → 2 dst laws)**: accept **6**; strictly hold **0** (none).
- **908 (`424AC0000000025` 福島復興再生特別措置法 → 6 dst laws)**: accept **5**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **909 (`424AC0000000031` 新型インフルエンザ等対策特別措置法 → 3 dst laws)**: accept **8**; strictly hold **0** (none).
- **910 (`425AC0000000027` 行政手続における特定の個人を識別するための番号の利用等に関する法律 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **911 (`425AC0000000096` 消費者の財産的被害等の集団的な回復のための民事の裁判手続の特例に関する法律 → 1 dst laws)**: accept **7**; strictly hold **0** (none).
- **912 (`426CO0000000155` 行政手続における特定の個人を識別するための番号の利用等に関する法律施行令 → 2 dst laws)**: accept **7**; strictly hold **0** (none).
- **913 (`430M60000100151` 年金生活者支援給付金の支給に関する法律施行規則 → 6 dst laws)**: accept **7**; strictly hold **0** (none).
- **914 (`504AC0000000015` 令和九年に開催される国際園芸博覧会の準備及び運営のために必要な特別措置に関する法律 → 3 dst laws)**: accept **6**; strictly hold **0** (none).
- **915 (`506AC0000000038` 二酸化炭素の貯留事業に関する法律 → 1 dst laws)**: accept **8**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **264** unique IDs (`W288-03`: 21, `W288-04`: 224, `W288-05`: 1, `W288-06`: 18; roles: `ch2_conj_chain_explicit`: 219, `ch3_same_sent_douhou`: 16, `ch3_same_sent_douhou_conj`: 9, `ch3b_same_sent_pinned_title_douhou`: 2, `ch4_same_sent_inline_abbrev_conj`: 1, `ch5_ctx_def_abbrev`: 3, `ch6_pinned_official_title_conj`: 13, `self_prose_contextual_verified`: 1; layers: `MainProvision`: 263, `SupplProvision`: 1).
- Strictly held in this wave: **29** unique IDs (`clause_tail_limiting_paren` 1, `ec18_reversion_or_transitional_source` 6, `ec19_closed_paren_valley` 1, `ec26_sibling_or_script_hazard` 4, `enclosing_conditional_paren` 11, `malformed_consecutive_subunits` 1, `trailing_paren_restriction` 5), still `未確定` in `open288.bin` and `pending288.tsv`. No guesses, exclusions, or reclassifications.
- `pending288.tsv` / `open288.bin`: **133,235** (`pending287` 133,499 minus 264).
- `round288.bin`: **154,934** rows (`存在` 145,517 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 241 union pinned current editions (111 source + 134 destination, 4 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Nineteen audit-only partitions (`design814/816/832/833/837/838/846/847/852/859/867/869/870/872/873/878/882/891/896.md`) contribute 0 rows to `round288.bin` and retain all 19 of their held IDs in `pending288.tsv` / `open288.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round288.lean` (`16,163,487` B) twice, independently, with exit code 0 (`Run 1: 4.0383s`, `Run 2: 3.6807s`).
