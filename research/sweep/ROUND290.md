# Round 290 formal integration

[前次の未確定スナップショット](../../data/open289.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/round290.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/open290.bin)

Formal Lean 4.12.0 proof verified (`Round290.lean` SHA-256 `b450cffe7ff0e0b7e6a04ba817b6b009daca7b6745434557c34b6ef7d82f8779`, `round290.bin` SHA-256 `c5bf43fcf586c1d0aad9c201a47693aad91e22a8a53878a034317662d70af8d0`, `open290.bin` SHA-256 `4eae1b118c0859e41b356ba4160263f8eec08495f5aaaf60f75e42c453db3e16`, `round290heads.bin` SHA-256 `03c7785345ccff1b6a76655fefad5fb2e9b6176d2fb06bdf53b519e72ee6566f`, independent 2-run exit code 0). Parent inputs match R289 published state (`pending289.tsv` `002c9a4558a823d71904cd1a4e516ee6c9faf2437052b2631f647bedf7adefa6`, `open289.bin` `010c4ed8c81939ee5341f6246a2f93a3867f8734444993430ce5923cb26a8191`, `round289.bin` `50d65e5b210ab3fcb13558354734772a5abb21756f18b39cdddf668077a9dd11`). Wave 290 integrates 257 unconditional primary-source confirmed citations (all 257 MainProvision: 253 cross-law [251 prose + 2 yomikae table Col0] + 4 self-law prose; advancing `0800_missing` S4 + S5 and breaking below 133,000 remaining unconfirmed down to 132,754) across 128 formal designs (`design1039.md`–`design1166.md`, incl. 7 zero-confirmed audit-only designs `design1103/1128/1138/1139/1142/1145/1157.md`; 121 adopting source laws -> 124 adopted destination laws within 254 union pinned current revisions): 177 `ch2_conj_chain_explicit`, 21 `ch3_same_sent_douhou`, 19 `ch6_pinned_official_title_conj`, 12 `ch5_ctx_def_abbrev`, 10 `ch3_same_sent_douhou_conj`, 9 `ch3b_same_sent_pinned_title_douhou`, 4 `self_prose`, 2 `ch4_same_sent_inline_abbrev_conj`, 2 `cross_table_col0`, 1 `ch3b_same_sent_pinned_title_douhou_conj`. Strictly held 36 citations (14 `enclosing_conditional_paren`, 4 `clause_tail_exclusion_paren`, 4 `trailing_paren_restriction`, 3 `clause_tail_limiting_paren`, 2 `ec18_reversion_or_transitional_source`, 2 `ec32_chain_final_nokitei_paren_cond_or_excl`, 1 `ec21_fiscal_year_bounded`, 1 `ec23_leadin_or_prev_para_paren_excl`, 1 `ec26_sibling_or_script_hazard`, 1 `ec31_minashite_tekiyou`, 1 `ec32_nokitei_paren_cond_or_excl`, 1 `ec35_competing_law_before_antecedent`, 1 `prose_inline_partial_article_restriction`) remain `未確定` in `pending290.tsv` and `open290.bin` without guessing or exclusion. One hundred forty-three newly required Wave 290 revision probes and 88 extended existing revision probes (preserving all 35 prior `S:` probes, +0 new `S:` probes) were registered in `egov_v2/future_wave_preflight.py` (total 954 revisions, 35 `S:` probes; full-coverage guard preserved; 38/38 sealed originals and 468/468 SHA256SUMS untouched). Live Wave 290 preflight (`preflight_ready`, 254 edition pins, 254/254 `common_body_projections` incl. 9 existing `S:` probes, `fixture-wave290` 8/8 invalid rejected) passed, and Primary/Independent bundles matched 512/512 files under one-shot `compare_runs.py`. S2-enabled `sweep/pages243.py` publishes `hofu-pages` with full incremental tree SHA parity.

## Decisions

- **1039 (`138AC0000000052` 担保付社債信託法 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1040 (`141AC0000000053` 公証人法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1041 (`308AC0000000011` 船舶安全法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1042 (`322AC0000000067` 地方自治法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1043 (`322AC0000000132` 農業協同組合法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1044 (`322AC0000000164` 児童福祉法 → 2 dst laws)**: accept **1**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1045 (`322CO0000000016` 地方自治法施行令 → 3 dst laws)**: accept **1**; strictly hold **2** (`ec35_competing_law_before_antecedent` 1, `trailing_paren_restriction` 1).
- **1046 (`322M40000800023` 船員法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1047 (`323AC0000000168` 少年法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1048 (`323AC1000000186` 消防法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1049 (`323M40000100050` 医療法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1050 (`323M40000341001` 消費生活協同組合法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1051 (`324AC0000000181` 中小企業等協同組合法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1052 (`324AC0000000270` 私立学校法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1053 (`325AC0000000177` 船主相互保険組合法 → 1 dst laws)**: accept **1**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1054 (`325AC0100000123` 精神保健及び精神障害者福祉に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1055 (`325AC1000000247` 狂犬病予防法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1056 (`325M50000840002` 船主相互保険組合法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1057 (`326AC0000000045` 社会福祉法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1058 (`326AC0000000185` 道路運送車両法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1059 (`326AC0100000219` 土地収用法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1060 (`326CO0000000006` 連合国財産の返還等に関する政令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1061 (`326M50010000054` 森林法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1062 (`327AC1000000028` 漁船損害等補償法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1063 (`327AC1000000180` 道路法 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1064 (`327CO0000000479` 道路法施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1065 (`327M50000040141` 歳入徴収官事務規程 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1066 (`329AC0000000162` 警察法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1067 (`329M50000002040` 自衛隊法施行規則 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1068 (`329M50000100037` 厚生年金保険法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1069 (`330M50002000022` 労働者災害補償保険法施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1070 (`331AC0000000007` 道路整備特別措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1071 (`331CO0000000221` 地方教育行政の組織及び運営に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1072 (`331CO0000000337` 国の債権の管理等に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1073 (`333AC0000000079` 下水道法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1074 (`333AC0000000106` 企業担保法 → 2 dst laws)**: accept **1**; strictly hold **1** (`prose_inline_partial_article_restriction` 1).
- **1075 (`333CO0000000207` 国家公務員共済組合法施行令 → 3 dst laws)**: accept **1**; strictly hold **2** (`clause_tail_limiting_paren` 1, `ec26_sibling_or_script_hazard` 1).
- **1076 (`334AC0000000123` 実用新案法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1077 (`335CO0000000259` 放射性同位元素等の規制に関する法律施行令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1078 (`335M50000100012` 国民年金法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1079 (`336AC0000000081` 技術研究組合法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1080 (`336M50000008006` 消防法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1081 (`337AC0000000066` 国税通則法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1082 (`337AC0000000069` 建物の区分所有等に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1083 (`337AC0000000150` 激甚災害に対処するための特別の財政援助等に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1084 (`337AC1000000141` 商店街振興組合法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1085 (`337CO0000000227` 外国居住者等の所得に対する相互主義による所得税等の非課税等に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1086 (`337M50000008017` 普通交付税に関する省令 → 1 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1087 (`338M50000800041` 船舶安全法施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1088 (`339AC0000000150` 日本電気計器検定所法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1089 (`339AC0000000170` 電気事業法 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1090 (`339M50000100038` 特別児童扶養手当等の支給に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1091 (`342AC0000000035` 登録免許税法 → 2 dst laws)**: accept **1**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1092 (`344AC0000000064` 職業能力開発促進法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1093 (`346M50002000024` 高年齢者等の雇用の安定等に関する法律施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1094 (`347CO0000000186` 沖縄振興開発金融公庫法施行令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1095 (`349M50000040042` 財政融資資金の管理及び運用の手続に関する規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1096 (`351M50000400089` 特定商取引に関する法律施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1097 (`353AC0000000081` 日本国と大韓民国との間の両国に隣接する大陸棚の南部の共同開発に関する協定の実施に伴う石油及び可燃性天然ガス資源の開発に関する特別措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1098 (`354AC0000000004` 民事執行法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1099 (`355AC0000000065` 農業経営基盤強化促進法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1100 (`357M50000040010` 銀行法施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`enclosing_conditional_paren` 1).
- **1101 (`360M50400000001` 風俗営業等の規制及び業務の適正化等に関する法律施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1102 (`362AC0000000030` 社会福祉士及び介護福祉士法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1103 (`363CO0000000360` 消費税法施行令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1104 (`403AC0000000036` 救急救命士法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1105 (`404AC0000000070` 自動車から排出される窒素酸化物及び粒子状物質の特定地域における総量の削減等に関する特別措置法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1106 (`404AC0000000075` 絶滅のおそれのある野生動植物の種の保存に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1107 (`405M50000002009` 絶滅のおそれのある野生動植物の種の保存に関する法律施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1108 (`407M50000100033` 原子爆弾被爆者に対する援護に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1109 (`408AC0000000109` 民事訴訟法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1110 (`409AC0000000048` 日本私立学校振興・共済事業団法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1111 (`409AC0000000132` 言語聴覚士法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1112 (`410AC1000000132` 金融機能の再生のための緊急措置に関する法律 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1113 (`410CO0000000412` 介護保険法施行令 → 2 dst laws)**: accept **1**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1114 (`411AC0000000042` 行政機関の保有する情報の公開に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1115 (`411AC0000000136` 組織的な犯罪の処罰及び犯罪収益の規制等に関する法律 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1116 (`411M50000100036` 介護保険法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1117 (`412AC0000000049` 弁理士法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1118 (`412CO0000000255` 国土交通省組織令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1119 (`412M50000500001` 特定家庭用機器再商品化法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1120 (`413AC0000000075` 社債、株式等の振替に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`ec23_leadin_or_prev_para_paren_excl` 1).
- **1121 (`413AC0000000093` 農林中央金庫法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1122 (`413AC0000000140` 独立行政法人等の保有する情報の公開に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1123 (`413M60000008001` 総務省組織規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1124 (`413M60000100001` 厚生労働省組織規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1125 (`413M60000400001` 経済産業省組織規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1126 (`414AC0000000014` 沖縄振興特別措置法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1127 (`414AC0000000189` 構造改革特別区域法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1128 (`414M60000012005` 社債、株式等の振替に関する命令 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **1129 (`415AC0000000027` 株式会社産業再生機構法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1130 (`415AC0000000100` 独立行政法人都市再生機構法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1131 (`415AC0000000118` 地方独立行政法人法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1132 (`415CO0000000329` 独立行政法人水資源機構法施行令 → 2 dst laws)**: accept **1**; strictly hold **1** (`ec31_minashite_tekiyou` 1).
- **1133 (`416AC0000000112` 武力攻撃事態等における国民の保護のための措置に関する法律 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1134 (`416AC1000000166` 特定障害者に対する特別障害給付金の支給に関する法律 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1135 (`416M60000100062` 医薬品、医療機器等の品質、有効性及び安全性の確保等に関する法律施行規則第百十四条の四十九第一項第三号に規定する講習等を行う者の登録等に関する省令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1136 (`416M60000400096` 鉱山保安法施行規則 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1137 (`416M60000400097` 鉱業上使用する工作物等の技術基準を定める省令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1138 (`417AC0000000097` 郵政民営化法 → 2 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`ec18_reversion_or_transitional_source` 2).
- **1139 (`417M60000010020` 土地改良登記規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **3** (`enclosing_conditional_paren` 3).
- **1140 (`418AC0000000051` 競争の導入による公共サービスの改革に関する法律 → 2 dst laws)**: accept **1**; strictly hold **1** (`trailing_paren_restriction` 1).
- **1141 (`418M60000100171` 障害者の日常生活及び社会生活を総合的に支援するための法律に基づく指定障害福祉サービスの事業等の人員、設備及び運営に関する基準 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1142 (`419AC0000000088` 更生保護法 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **3** (`ec32_chain_final_nokitei_paren_cond_or_excl` 2, `ec32_nokitei_paren_cond_or_excl` 1).
- **1143 (`419M60000002052` 金融商品取引業等に関する内閣府令 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1144 (`419M60000800080` 地域公共交通の活性化及び再生に関する法律施行規則 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1145 (`420AC0100000081` 障害のある児童及び生徒のための教科用特定図書等の普及の促進等に関する法律 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`enclosing_conditional_paren` 2).
- **1146 (`420M60000442001` 経済産業省・財務省・内閣府関係株式会社商工組合中央金庫法施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1147 (`421AC0000000063` 株式会社地域経済活性化支援機構法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1148 (`421AC0000000066` 公文書等の管理に関する法律 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1149 (`421M60000002058` 消費者庁組織規則 → 3 dst laws)**: accept **2**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1150 (`423AC0000000108` 再生可能エネルギー電気の利用の促進に関する特別措置法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1151 (`423AC0100000113` 株式会社東日本大震災事業者再生支援機構法 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1152 (`423AC1000000110` 平成二十三年三月十一日に発生した東北地方太平洋沖地震に伴う原子力発電所の事故により放出された放射性物質による環境の汚染への対処に関する特別措置法 → 1 dst laws)**: accept **3**; strictly hold **0** (none).
- **1153 (`423CO0000000112` 東日本大震災の被災者等に係る国税関係法律の臨時特例に関する法律施行令 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1154 (`423M60001F9A001` 認可特定保険業者等に関する命令 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1155 (`424AC0000000065` 子ども・子育て支援法 → 2 dst laws)**: accept **1**; strictly hold **1** (`ec21_fiscal_year_bounded` 1).
- **1156 (`425AC0000000048` 国際的な子の奪取の民事上の側面に関する条約の実施に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1157 (`425M60080000005` 実用発電用原子炉及びその附属施設の位置、構造及び設備の基準に関する規則 → 1 dst laws) [AUDIT-ONLY]**: accept **0**; strictly hold **2** (`clause_tail_limiting_paren` 2).
- **1158 (`426M60000100121` 難病の患者に対する医療等に関する法律施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1159 (`427AC0000000033` 令和三年東京オリンピック競技大会・東京パラリンピック競技大会特別措置法 → 3 dst laws)**: accept **3**; strictly hold **0** (none).
- **1160 (`427AC0000000034` 平成三十一年ラグビーワールドカップ大会特別措置法 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1161 (`429M60000800063` 住宅確保要配慮者に対する賃貸住宅の供給の促進に関する法律施行規則 → 2 dst laws)**: accept **1**; strictly hold **1** (`clause_tail_exclusion_paren` 1).
- **1162 (`430AC0000000080` 特定複合観光施設区域整備法 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1163 (`431AC0000000018` 令和七年に開催される国際博覧会の準備及び運営のために必要な特別措置に関する法律 → 2 dst laws)**: accept **2**; strictly hold **0** (none).
- **1164 (`502M60000200047` 漁業法施行規則 → 1 dst laws)**: accept **2**; strictly hold **0** (none).
- **1165 (`505M60000100072` 中小事業主が行う事業に従事する者等の労働災害等に係る共済事業に関する法律施行規則 → 2 dst laws)**: accept **3**; strictly hold **0** (none).
- **1166 (`506AC0000000018` 地域における生物の多様性の増進のための活動の促進等に関する法律 → 3 dst laws)**: accept **3**; strictly hold **0** (none).

## Counts and ledger integrity

- Accepted difference: **257** unique IDs (`W290-01`: 2, `W290-03`: 19, `W290-04`: 198, `W290-06`: 38; roles: `ch2_conj_chain_explicit`: 177, `ch3_same_sent_douhou`: 21, `ch3_same_sent_douhou_conj`: 10, `ch3b_same_sent_pinned_title_douhou`: 9, `ch3b_same_sent_pinned_title_douhou_conj`: 1, `ch4_same_sent_inline_abbrev_conj`: 2, `ch5_ctx_def_abbrev`: 12, `ch6_pinned_official_title_conj`: 19, `cross_table_col0`: 2, `self_prose`: 4; layers: `MainProvision`: 257).
- Strictly held in this wave: **36** unique IDs (`clause_tail_exclusion_paren` 4, `clause_tail_limiting_paren` 3, `ec18_reversion_or_transitional_source` 2, `ec21_fiscal_year_bounded` 1, `ec23_leadin_or_prev_para_paren_excl` 1, `ec26_sibling_or_script_hazard` 1, `ec31_minashite_tekiyou` 1, `ec32_chain_final_nokitei_paren_cond_or_excl` 2, `ec32_nokitei_paren_cond_or_excl` 1, `ec35_competing_law_before_antecedent` 1, `enclosing_conditional_paren` 14, `prose_inline_partial_article_restriction` 1, `trailing_paren_restriction` 4), still `未確定` in `open290.bin` and `pending290.tsv`. No guesses, exclusions, or reclassifications.
- `pending290.tsv` / `open290.bin`: **132,754** (`pending289` 133,011 minus 257; breaks below 133,000).
- `round290.bin`: **155,415** rows (`存在` 145,998 + `制定時のみ` 9,416 + `未確定` 1 [`11476`]).

## Editions and verification

All 254 union pinned current editions (128 source + 141 destination, 15 intersecting) record API XML SHA-256 and legacy `laws.zip` XML SHA-256 separately (`canonical_xml_equal = true`, `exact_bytes_equal = false` for all). Seven audit-only partitions (`design1103/1128/1138/1139/1142/1145/1157.md`) contribute 0 rows to `round290.bin` and retain all 17 of their held IDs in `pending290.tsv` / `open290.bin`. The negative mutation audit rejected all 8 synthetic mutations. Lean 4.12.0 (`Lean (version 4.12.0, x86_64-w64-windows-gnu, commit dc2533473114, Release)`) verified `Round290.lean` (`16,206,081` B) twice, independently, with exit code 0 (`Run 1: 3.7881s`, `Run 2: 3.6339s`).
