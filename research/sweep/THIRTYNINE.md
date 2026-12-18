# 法譜　第39次の再検査

[第38次](THIRTYEIGHT.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/thirtynine.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/500e7c0338a0f734d467ed5831cd07f4e1644b58/data/open39.bin) ／ [反例検査](audit39.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先116,059（存在116,030、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,607、未確定168,753。後二者の収録先IDは空。前次169,695から区画順に0、742、96、75、7、22、0の計942を分離。収録版942と制定時0を区別した。

## 読み替えの対象と未確認の範囲

12月15日検査。第2区画では表外の引用など2,351件のうち既試行58件を分け、2,293件を照合。742件で収録先を確認し、1,551件を保留した。第6区画では、直後に限定句のある指定を含め、原語のある項や号と元位置を対照した。文をまたぐ列挙や入れ子の読み替えをすべて展開したわけではない。

第5区画の追補7件は、[平成25年法律第63号の改正箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#CA00053)と[附則第5条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00340)、または[旧第46条第5項の削除](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#CA00015)と[附則第86条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00822)等を元条文と照合した。改正直前の規定と存続条件を一組で確認する必要があり、7件とも保留。別記373件は第38次から引き継いだ。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常168,380と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/thirtynine.py、python research/sweep/webthirtynine.py、python research/sweep/audit39.py、python research/sweep/check_partition.py thirtyeight thirtynine、lean research/sweep/Thirtynine.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,321、項号31,751、制定時の条852、第7次以降の制定時項号916キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
