# 法譜　第18次の再検査

[第17次](SEVENTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/71f3f3b295fdc7b0743e0d6f3e3ce4548f82349c/data/eighteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/71f3f3b295fdc7b0743e0d6f3e3ce4548f82349c/data/open18.bin) ／ [制定資料](acts18.json) ／ [反例検査](audit18.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先80,094（存在80,065、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,108、未確定206,217。後二者の収録先IDは空。前次207,363から区画順に363、191、255、94、100、143、0の計1,146を分離。収録版1,129、制定時17（衆議院8資料9箇所）。

## 読替前後の照合

- [107463](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-107463)・107464。[建築基準法施行規則8条の2の2](https://laws.e-gov.go.jp/law/325M50004000040/20261124_508M60000800088#Mp-At_8_2_2)の表の中欄を4条1項4号ハで一度置き換えると、「同令」の先行名は[建築物のエネルギー消費性能の向上等に関する法律施行規則](https://laws.e-gov.go.jp/law/428M60000800005/20250401_506M60000800111#Mp-At_9)。9条1項が3条と4条を準用し、3条4項・4条2項がある。
- 公共用地の取得に関する特別措置法施行令4条の表では95条2項の3号を除外する一方、[同法27条](https://laws.e-gov.go.jp/law/336AC0000000150/20220401_502AC0000000049#Mp-At_27)では4号を除外。100条の2の有無にも差がある。関連41件は時点の確認待ち。上記2項目は[検査コード](context18.py)で再現。
- 054321・323・325・327・328・329・331・332・333。社会保険診療報酬請求書審査委員会関係の規程13条について、[令7法87第29条](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01270)の[旧16](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01341)・[18](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01339)・[19](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01338)・[21条](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01336)の移動を確認。指定された語を旧版で置換し、新19・21・22・24条の計9項と空白を除いて一致。規程5・6条の参照番号は変わり、13条は比較2版で同文。官報正誤、改正経緯と適用は保留。追補のみ。
- 341178は[昭36法139](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/03819610616139.htm#CA00032)と[御署名原本の画像5左頁七](https://www.digital.archives.go.jp/img/685065#5)に読点の差。原本からの後続改正を反映すると掲載抄と一致。恩給関係16件はいずれも掲載先から独立した適用版の特定を保留。

[残件](https://github.com/consulojichannel/-jp-houritu/blob/71f3f3b295fdc7b0743e0d6f3e3ce4548f82349c/data/open18.bin)はgzip JSON。未確定の十進IDごとに区画と理由を記載。「方法と再開条件」は区画番号から1を引いた位置。通常205,844、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補582は内数。検証不能認定0。

ルートで python research/sweep/eighteen.py、python research/sweep/webeighteen.py、python research/sweep/audit18.py、python research/sweep/check_partition.py seventeen eighteen、lean research/sweep/Eighteen.lean を実行。原本は python research/sweep/context18.py laws.zip と python research/sweep/medcheck.py laws.zip med22.xml medrule22.xml med87.htm で検査。laws.zip は当時のe-Gov一括、残りは[版とハッシュ](medpins.json)のprev・reg・billの順で保存。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条23,263、項号21,943、制定時の条821、第7次以降の制定時項号807キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
