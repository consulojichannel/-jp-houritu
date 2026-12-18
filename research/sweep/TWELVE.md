# 法譜　第12次の再検査

[第11次](ELEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/782d533847b2d03e5cb2441bb9623857b3405a02/data/twelve.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/782d533847b2d03e5cb2441bb9623857b3405a02/data/open12.bin) ／ [制定資料](acts12.json) ／ [反例検査](audit12.py)

2026-12-14の固定887,430行中、初回未解決293,419行を同一IDで追跡。累計で収録先72,359（存在72,330、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,322、未確定214,738。後二者の221,060行は収録先IDなし。第11次216,692行から区画順に877、170、221、55、57、574、0を追加。計1,954のうち収録1,886、制定時68（衆議院11資料35箇所）。

## 原文から検査する

- [876251](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-876251)の元は本則2条。先は昭和60年法律34号附則97条1項。先が附則の69件はすべて元XMLの本則で一致。[元条索引](source12.json)は元版、XMLのSHA256、元条、文字位置、所属、先条、先項の順。
- [652387](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-652387)では[送付案](https://kokkai.ndl.go.jp/simple/detailPDF?minId=110214410X00519850221&page=61)附則110条が[参院修正](https://kokkai.ndl.go.jp/simple/detailPDF?minId=110214410X01719850423&page=32)で[成立法](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/10219850501034.htm)附則111条に移る。適用する時点や掲載本文との差は保留。
- [180828](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-180828)は[衆院修正](https://kokkai.ndl.go.jp/simple/detailPDF?minId=101905254X05319540521&page=5)で35条の2を追加。[原議案](https://kokkai.ndl.go.jp/simple/detailPDF?minId=101915254X06219540615&page=6)と区別し、対象版の確認まで保留。

open12.bin は gzip JSON。未確定キーはJP261214-を除く十進番号（先頭ゼロなし）。区画番号と理由、方法と再開条件の区画番号−1、初回の同IDを参照。通常214,365、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補497 IDは残件の内数。うち50 IDを更新（委員会12、番号候補39、重複1）。検証不能認定0。

ルートで python research/sweep/twelve.py、python research/sweep/webtwelve.py、python research/sweep/audit12.py、python research/sweep/source12.py、lean research/sweep/Twelve.lean。source12.py の引数に当時のe-Gov一括ZIPを指定すると元XMLも照合。版・項号等8件、議会資料3件、元と先の区別2件の反例を拒否。Lean 4.12.0終了0。収録条22,201、項号20,614、制定時の条706、第7次以降の制定時項号627キーの配布表への所属を確認。抽出、解釈、適用時点や法的妥当性は証明対象外。全行の個別精読を意味しない。
