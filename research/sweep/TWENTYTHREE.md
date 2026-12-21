# 法譜　第23次の再検査

[第22次](TWENTYTWO.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/39b8cc0ff5248c1ad37796f8a4b5e1accb0afeeb/data/twentythree.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/39b8cc0ff5248c1ad37796f8a4b5e1accb0afeeb/data/open23.bin) ／ [反例検査](audit23.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先86,079（存在86,050、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,170、未確定200,170。後二者の収録先IDは空。前次201,157から区画順に391、206、59、24、61、246、0の計987を分離。収録版926と制定時61を区別した。

- [223917](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-223917)は正式名「森林法」の末尾だけを略称「法」と解釈すると別法に結びつく。[森林法12条3項](https://laws.e-gov.go.jp/law/326AC1000000249/20260401_507AC0000000048#Mp-At_12-Pr_3)とXML順の前条を確認。一方、[251772](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-251772)は最低賃金法37条5項の指定に対し、収録版は3項まで。3項に25条5項の記載があっても自動訂正しない。
- 716164・811754・811857・811906は[平成24年法律63号の衆議院掲載文](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/18020120822063.htm#DA01520)で、DA01520の直後にある二つの段落のうち後の「第百六条」を参照。専用のアンカーがないためDA01521の直前までを照合。[制定時資料とハッシュ](acts23.json)。
- [令和2年法律52号附則6条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/20120200612052.htm#DA00389)の元号表記変更を4件に追補。平成36年3月31日と令和6年3月31日は同日で、この変更から期限延長は導けない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常199,797と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentythree.py、python research/sweep/webtwentythree.py、python research/sweep/audit23.py、python research/sweep/check_partition.py twentytwo twentythree、lean research/sweep/Twentythree.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条24,489、項号23,525、制定時の条822、第7次以降の制定時項号810キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
