# 法譜　第43次の再検査

[第42次](FORTYTWO.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/fortythree.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/384b4930a3e1400730ca4ea6e32bc65a25213d1c/data/open43.bin) ／ [反例検査](audit43.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先117,048（存在117,019、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,817、未確定167,554。後二者の収録先IDは空。前次167,908から区画順に37、60、62、14、13、168、0の計354を分離。収録版337と制定時17を区別した。

[総務省令の収録版](https://laws.e-gov.go.jp/law/417M60000008043/20260924_507M60000008087)の添付第三号様式 2FH00000065474.pdf 2頁備考五（SHA256 a9e6078a3a0c12a6ab6480596e2103b8042daa221f491bdd9b75c4d41a024a10）で[平成17年政令55号](https://laws.e-gov.go.jp/law/417CO0000000055/20260924_507CO0000000237)第7条を明記。677575～577は7・14・7条、677635～637は7・28・7条、677659～660は7・29条。29条から14条を経由し、28条では第2～11条の準用と意見陳述に関する第12条を区別。備考六・第六号様式の追加照合22件はこの8件に含めない。

716459・460・463・464は表の番号列を除き物理3列目を第二欄として照合。[昭和60年法律34号附則](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/10219850501034.htm#DA01188)の制定時に限る。556359・369では同じ条番号を持つ別の10省令を排し、定義先410M50004700002を照合。第7区画は373件を継続。旧版や追補資料を別の行として加算していない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常167,181と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/fortythree.py、python research/sweep/webfortythree.py、python research/sweep/audit43.py、python research/sweep/check_partition.py fortytwo fortythree、lean research/sweep/Fortythree.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,543、項号32,023、制定時の条869、第7次以降の制定時項号946キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
