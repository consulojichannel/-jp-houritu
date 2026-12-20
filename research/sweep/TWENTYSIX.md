# 法譜　第26次の再検査

[第25次](TWENTYFIVE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/dac6bca02d718b6a87d359bc3494c6abbfdd3039/data/twentysix.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/dac6bca02d718b6a87d359bc3494c6abbfdd3039/data/open26.bin) ／ [反例検査](audit26.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先88,644（存在88,615、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,452、未確定197,323。後二者の収録先IDは空。前次198,054から区画順に113、123、80、34、172、209、0の計731を分離。収録版559と制定時172を区別した。

- [015113](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-015113)の「第四号の一定価額」と[707783](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-707783)の「第一号の一般保険料」は後続の一が枝番の数字ではない。直結号の検査で「の一定価額」「の一般保険料」の場合を区別し、先XMLの4号と1号を再照合した。
- 平成16年法律130号と132号は同じ附則8条の2を持つ。[平成21年法律62号の国側](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/17120090626062.htm#CA00028)と[地方側](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/17120090626062.htm#CA00042)の追加箇所と後の改正文を区別した。652132・652140は追補のみ。[今回の制定時資料](acts26.json)。
- [454819](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-454819)など5件は規則一―一二5条の読替指示。[規則九―八―九七](https://www.jinji.go.jp/content/000014551.pdf#page=39)の39〜40頁で26条1項2号を比較。空白除去後、2017・2021年版120字は下段、収録版117字は上段に一致し、逆の突合は不一致。[26頁](https://www.jinji.go.jp/content/000014551.pdf#page=26)は17〜19条削除、[59頁](https://www.jinji.go.jp/content/000014551.pdf#page=59)は施行日。5〜10条は2017年版で既に削除されている。10条の削除改正文や特例適用の確認は残り、元番号の補正はしていない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常196,950と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentysix.py、python research/sweep/webtwentysix.py、python research/sweep/audit26.py、python research/sweep/check_partition.py twentyfive twentysix、lean research/sweep/Twentysix.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条25,242、項号24,557、制定時の条825、第7次以降の制定時項号823キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
