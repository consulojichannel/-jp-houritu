# 法譜　第19次の再検査

[第18次](EIGHTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e8e6864cc7aed86dfc45859af93c25406d75d97b/data/nineteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/e8e6864cc7aed86dfc45859af93c25406d75d97b/data/open19.bin) ／ [反例検査](audit19.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先80,644（存在80,615、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,108、未確定205,667。後二者の収録先IDは空。前次206,217から区画順に51、217、71、3、27、181、0の計550を分離。今回の追加は全て収録版の参照先。

## 公共用地の表にある41件

[271062](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-271062)を含む前次保留41件は[2011・2018・2020年のXML](land19.json)で対照。施行令4条の表の上欄3件は特措法27条、中下欄38件は土地収用法。3表目だけ下欄に102条の2第3項がない。95条への直接指定は全て1項で、2項の除外号や100条の2自体を直接指すIDはない。

[平13法103附則9条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010711103.htm#DA00137)は100条の2を追加。[平29法45の改正](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19320170602045.htm#CA01329)により土地収用法95条2項の旧3号は4号へ移り、[329条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19320170602045.htm#CA01394)は特措法27条の除外号を変更した。旧3号と新4号は同文で、新3号とは異なる。両変更の逆算で中欄を再現できるが、逆算文は当時の原本として扱えない。**収録版の文面と中欄に差がある。** 直接の参照先の特定に限定し、読替全体の効力・適用は保留。

## 追補と保留の読み方

- [347076](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-347076)・347077・347081・347082。[関税定率法施行規則15条](https://laws.e-gov.go.jp/law/344M50000040016/20260401_508M60000040016#Mp-At_15)は令54条2項を指定する。[収録令54条](https://laws.e-gov.go.jp/law/329CO0000000155/20260401_508CO0000000085#Mp-At_54)では2項は提出手続、52条を準用するのは3項。番号は補正せず旧版の時点確認を待つ。
- 年金関係24件の掲載抄25箇所を対照。平成12年法21附則11条の新2項は[平16法130第17条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15920040623130.htm#CA00435)で追加。[19条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15920040623130.htm#CA00461)の2007年改正はこの2項の5件に適用しない。
- [残件](https://github.com/consulojichannel/-jp-houritu/blob/e8e6864cc7aed86dfc45859af93c25406d75d97b/data/open19.bin)はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。「今回指定外」38,904件は作業区分を別のキーにも保存し、初回の保留理由と確認事項を併記した。通常205,294、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補586は内数。検証不能認定0。

ルートで python research/sweep/nineteen.py、python research/sweep/webnineteen.py、python research/sweep/audit19.py、python research/sweep/check_partition.py eighteen nineteen、lean research/sweep/Nineteen.lean を実行。原本は python research/sweep/land19.py laws.zip 旧XMLフォルダ と python research/sweep/customs19.py laws.zip で検査。laws.zip は当時の一括、旧XMLはland19.json記載の名前で保存。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条23,366、項号22,091、制定時の条821、第7次以降の制定時項号807キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
