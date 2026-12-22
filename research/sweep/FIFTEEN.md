# 法譜　第15次の再検査

[第14次](FOURTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/b85ae5b181aa8f1f428fadf4bd35c8e6d032befa/data/fifteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/b85ae5b181aa8f1f428fadf4bd35c8e6d032befa/data/open15.bin) ／ [制定資料](acts15.json) ／ [反例検査](audit15.py)

2026-12-14固定887,430行中、初回未解決293,419行の内訳は収録先77,154（存在77,125、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,675、未確定209,590。後二者216,265行の収録先IDは空欄。前次211,483行から区画順に1,242、71、252、149、132、47、0を追加。計1,893のうち収録1,742、制定時151（衆議院72資料92箇所）。相対パス47件は公式27原本を再取得してSHA256一致を確認し、公的URLに置換。

## 表の見かけと実際の列

- [表の検査データ](grid15.json)はID末尾6桁ごとに元版、XMLのSHA256、元条、文字位置、物理列、論理列、先行する横結合で増えた幅、当該セル幅、第1区画での採用有無。幅の別検査外は幅2値がnull。第1区画採用1,242と幅検査1,029（重複35）の計2,236位置で再構成し差0。幅検査中172件は先行する横結合の補正が必要で、うち18件は縦結合の補正も必要。
- [政令74号3条の14件](fund14.json)は縦結合6件と上下罫線の接続8件。792305・792960は中欄。792309は9行目、792971は252行目が起点候補。第1区画8件と次段の第5区画6件で本次追加0。先の旧版や法令の適用時点は保留。
- [449277](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-449277)等4件の年・法令番号・題名の反例を御署名原本で追補。番号一致だけでは採用しない。

open15.bin は gzip JSON。未確定キーはJP261214-を除く十進番号。区画番号と理由、方法と再開条件の区画番号−1、初回同IDを参照。通常209,217、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補579 IDは残件の内数。検証不能認定0。

ルートで python research/sweep/fifteen.py、python research/sweep/webfifteen.py、python research/sweep/audit15.py、lean research/sweep/Fifteen.lean。表の原本検査は python research/sweep/grid15.py 当時の一括ZIP（lxml使用）、python research/sweep/fund_check.py 当時の一括ZIP。版・項号等8件と同名異法21件の反例を拒否。Lean 4.12.0終了0。収録条22,719、項号21,231、制定時の条810、第7次以降の制定時項号756キーの配布表への所属を確認。抽出、解釈、適用時点や法的妥当性は証明対象外。全行の個別精読を意味しない。
