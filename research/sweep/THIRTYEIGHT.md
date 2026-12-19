# 法譜　第38次の再検査

[第37次](THIRTYSEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/thirtyeight.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/4e1733a016722cdd39bf18d82fe1363d89928cd8/data/open38.bin) ／ [反例検査](audit38.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先115,117（存在115,088、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,607、未確定169,695。後二者の収録先IDは空。前次170,405から区画順に223、207、62、146、29、43、0の計710を分離。収録版458と制定時252を区別した。

## 制定時と収録版の区別

12月15日検査。第1区画223件は元XMLと衆議院の制定時本文を照合した。先附則の指定が列挙の起点にある21件は元の抽出値を残し、先を附則として再構成。第5区画29件と合わせて252件は制定時の確認に限り、収録先を空欄にした。

- 819465・819562・819609の[平成24年法律第63号附則第72条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#DB01161)は項のアンカーが他の段落と重複するため条見出しに移動。見出し後の「３　前二項の場合」で確認できる。
- 第5区画の61件は追加資料の照合に限った。平成25年法律第106号52件、平成24年法律第16号7件と同第30号1件を同年の第63号に取り違えないよう定義位置を記録した。残り1件は令和2年法律第40号による附則第49条の2の追加を追跡した。
- 別記373件のうち3件を追加照合し、いずれも保留を維持した。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常169,322と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/thirtyeight.py、python research/sweep/webthirtyeight.py、python research/sweep/audit38.py、python research/sweep/check_partition.py thirtyseven thirtyeight、lean research/sweep/Thirtyeight.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,177、項号31,544、制定時の条852、第7次以降の制定時項号916キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
