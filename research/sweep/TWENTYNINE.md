# 法譜　第29次の再検査

[第28次](TWENTYEIGHT.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/twentynine.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/c3839f113aa172a04f2bcee222e89748a683a30c/data/open29.bin) ／ [反例検査](audit29.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先96,142（存在96,113、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,100、未確定189,177。後二者の収録先IDは空。前次191,870から区画順に202、1834、27、35、592、3、0の計2,693を分離。収録版2,101と制定時592を区別した。

- 2班1,834件で読替元2,001出現を収録XMLから再取得し、前後・位置を照合。本文1,924、号内60、ただし書14、同一項の本文とただし書にまたがる3。115704・115705は[高圧ガス保安法58条の21](https://laws.e-gov.go.jp/law/326AC0000000204/20251001_507AC0000000044#Mp-At_58_21)の1項で原語0回、2項で1回。資格名で区別する理容師法・美容師法と、置換前の均等法を指す調停5件も同文による誤結合を検査。
- 4班のうち117757・784058・784060・784205は[民事訴訟法5条](https://laws.e-gov.go.jp/law/408AC0000000109/20260624_508AC0000000046#Mp-At_5)の表の左欄、833523は[農業保険法98条1項](https://laws.e-gov.go.jp/law/322AC0000000185/20220401_502AC0000000008#Mp-At_98)の同欄で号を照合した。後者の7行目は四、七は13行目。号ラベルの一意性と欄の内容を確認したものだけを照合用集合に追加。Lean は表の読み方を証明しない。
- 5班592件は平成24年法律63号の制定時限定。[附則72条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#DB01161)は見出し直後の本文で照合。別記の温室効果ガス関係20件は旧版と収録版が異なり、未確定のまま。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常188,804と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentynine.py、python research/sweep/webtwentynine.py、python research/sweep/audit29.py、python research/sweep/check_partition.py twentyeight twentynine、lean research/sweep/Twentynine.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条26,974、項号26,706、制定時の条841、第7次以降の制定時項号859キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
