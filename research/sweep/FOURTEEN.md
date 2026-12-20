# 法譜　第14次の再検査

[第13次](THIRTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/fourteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/2252e815089bdbd60a5409f06e358ad2170a5f2c/data/open14.bin) ／ [制定資料](acts14.json) ／ [反例検査](audit14.py)

2026-12-14固定887,430行中、初回未解決293,419行の内訳は収録先75,412（存在75,383、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,524、未確定211,483。後二者218,007行の収録先IDは空欄。前次212,960行から区画順に835、278、178、59、42、85、0を追加。計1,477のうち収録1,344、制定時133（衆議院36資料63箇所）。相対パスだった8件は衆議院原本を再取得してSHA256一致を確認し、公的URLに置換。

- [156681](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-156681)など14件は同名異法。[同名6法令](homonym14.json)のXMLで法令番号と元文の題名・年・番号の直結を確認。題名だけでは採用しない。
- [180828](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-180828)は前次の異文を再調査。[昭和29年法律200号の御署名原本](https://www.digital.archives.go.jp/img/682405#6)で旧準軍人の表記を確認。[昭和30年法律144号附則17項](https://www.digital.archives.go.jp/img/673635#12)と[昭和38年法律113号](https://www.digital.archives.go.jp/img/683385#2)の改正操作を含めて再構成。空白を除く385文字が[掲載先](https://laws.e-gov.go.jp/law/212AC0000000048/20230401_503AC0000000061)に一致。官報正誤の有無と改正法自体の適用版は保留。
- [旧通算年金通則法](pension181.json)の53件は廃止前明示41、旧の接頭辞12。4条1項5号は改正を受けた。[廃止と共済組合の長期給付に関する存続](pension181-scope.json)を区別し、制定時の列挙で補わない。
- [農林関係](farm16.json)60件の位置を突合。612595・612737の移動と、旧4項が5項、旧5項が6項に移り[新4項を挿入](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15920040611104.htm#CA00967)した6件を別記。これらの追補では減算しない。

open14.bin は gzip JSON。未確定キーはJP261214-を除く十進番号。区画番号と理由、方法と再開条件の区画番号−1、初回同IDを参照。通常211,110、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補565 IDは残件の内数。検証不能認定0。

ルートで python research/sweep/fourteen.py、python research/sweep/webfourteen.py、python research/sweep/audit14.py、python research/sweep/pension_check.py、lean research/sweep/Fourteen.lean。年金原本は上のJSON記載の順にp181.htm、p152.htm、p34.htmとし、そのフォルダをpension_check.pyに渡すと一次資料も検査する。版・項号等8件、同名異法42件の反例を拒否。Lean 4.12.0終了0。収録条22,585、項号21,092、制定時の条752、第7次以降の制定時項号690キーの配布表への所属を確認。抽出、解釈、適用時点や法的妥当性は証明対象外。全行の個別精読を意味しない。
