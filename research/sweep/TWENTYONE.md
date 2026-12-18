# 法譜　第21次の再検査

[第20次](TWENTY.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/30fcb7c4f643347fce2e1e562e5bb297c29646da/data/twentyone.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/30fcb7c4f643347fce2e1e562e5bb297c29646da/data/open21.bin) ／ [反例検査](audit21.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先82,649（存在82,620、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,109、未確定203,661。後二者の収録先IDは空。前次204,468から区画順に181、44、223、325、4、30、0の計807を分離。収録版806と制定時1を区別した。

- [258471](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-258471)の旧公営住宅法施行令をめぐる読替では[平成23年法律37号32条の制定文](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/17720110502037.htm#CA00366)を参照。現在の適用は未判定。[資料の照合情報](acts21.json)。
- 別枠373のうち6件で施行時点等を追補。令4政令327号の附則に関する日付と期間の始期を区別。追補590は残件の内数。
- 残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外38,743は作業区分。通常203,288と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentyone.py、python research/sweep/webtwentyone.py、python research/sweep/audit21.py、python research/sweep/check_partition.py twenty twentyone、lean research/sweep/Twentyone.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条23,730、項号22,500、制定時の条822、第7次以降の制定時項号808キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
