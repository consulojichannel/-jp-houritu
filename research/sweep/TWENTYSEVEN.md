# 法譜　第27次の再検査

[第26次](TWENTYSIX.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/twentyseven.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/883f4910aa8965ae6073f8bf04cb8f56e08f449e/data/open27.bin) ／ [反例検査](audit27.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先90,157（存在90,128、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,506、未確定195,756。後二者の収録先IDは空。前次197,323から区画順に84、1308、44、44、55、32、0の計1,567を分離。収録版1,513と制定時54を区別した。

- 3班44件は元の本則と先の附則を分離。収録XMLの所属と位置を照合し、両側を入れ替えた44件を拒否した。前次の別記12件はこの内数。先の附則の番号には S を付けた。
- 881582・881591 は[衆議院の制定法第5号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/21320240612047.htm#DA01030)とその下のイ・ハを分け、資料リンクと照合キーの階層を確認。Lean はキーの所属だけを扱い、枝の法的解釈や適用時期は証明しない。
- 7班の5件は平成25年法律第63号附則49条の2に関する追補。解決数に加えていない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常195,383と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentyseven.py、python research/sweep/webtwentyseven.py、python research/sweep/audit27.py、python research/sweep/check_partition.py twentysix twentyseven、lean research/sweep/Twentyseven.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条25,602、項号25,005、制定時の条839、第7次以降の制定時項号843キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
