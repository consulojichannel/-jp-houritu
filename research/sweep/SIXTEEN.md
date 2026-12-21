# 法譜　第16次の再検査

[第15次](FIFTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/85c0f580d894e3178b48a8ccd044cbb5e00129e1/data/sixteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/85c0f580d894e3178b48a8ccd044cbb5e00129e1/data/open16.bin) ／ [制定資料](acts16.json) ／ [反例検査](audit16.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先77,974（存在77,945、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,903、未確定208,542。後二者の収録先IDは空。前次209,590から区画順に513、68、81、133、228、25、0の計1,048を分離し、収録版820、制定時228。元位置の重複なし。

## 読替表と制定資料

- 第1区画では表を指定する欄名、規定欄、原語の位置を照合。建築基準法施行令136条の2の11ではイの「法」とロの政令内の列挙を分離。表の範囲や指示先を復元できない場合は保留。
- [平成25年法律63号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00727)189件と[平成13年法律101号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010704101.htm#DA00078)39件の制定時の構造を確認。2資料13箇所。改正前の法令の全文や適用時点は未確定。
- [前次の列補正](fund14.json)14件中、792307・792961・792964・792967・792971・793034は表通算行、物理列、論理列、起点を再照合。792307の本則1条と792971の附則63条2項を区別。後者は257行目の上欄の起点候補が252行目。6件は制定時の189件の内数。
- [残件](https://github.com/consulojichannel/-jp-houritu/blob/85c0f580d894e3178b48a8ccd044cbb5e00129e1/data/open16.bin)はgzip JSONでIDの数字部分をキーに区画・理由を記載。「方法と再開条件」は区画番号から1を引いた位置。通常208,169、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補573は内数。別記の末尾検査157件中、一致142、起点なし9、異文6。末尾一致だけで同一法令とはしない。検証不能認定0。

ルートで python research/sweep/sixteen.py、python research/sweep/websixteen.py、python research/sweep/audit16.py、python research/sweep/check_partition.py fifteen sixteen、lean research/sweep/Sixteen.lean を実行。版・項号等の反例8件を拒否。Lean 4.12.0終了0。収録条22,890、項号21,442、制定時の条810、第7次以降の制定時項号759キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。機械照合を含み全行の個別精読ではない。
