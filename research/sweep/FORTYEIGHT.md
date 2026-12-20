# 法譜　第48次の再検査

[第47次](FORTYSEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/fortyeight.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/open48.bin) ／ [反例検査](audit48.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先119,022（存在118,993、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,845、未確定165,552。後二者の収録先IDは空。前次165,777から区画順に45、46、30、26、28、50、0の計225を分離。収録版197と制定時28を区別した。

制定時のみ28件は[平成25年法律63号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm)19件と[昭和60年法律34号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/10219850501034.htm)9件。附則の条番号と項号を主文から区別した。第5区画の追加資料1,640件は抽出位置と抜粋を再照合したが、引用と条件の係り、別列、時点の課題を残し未確定を維持。

第2区画の親文内の表84件は収録先46件、保留38件。652193は同一セル内の平成16年政令298号を確認し、前行の297号を排除した。840315・840318など12件では政令251号とその引用先の[平成30年法律71号附則](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19620180706071.htm#DA00302)を区別。附則7・8条の制定時資料だけで適用版を確定せず、この回の採用数に含めていない。親文と表に展開された同じXML文字は抽出IDを両方保持し、別個の原本として数えない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常165,179と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/fortyeight.py、python research/sweep/webfortyeight.py、python research/sweep/audit48.py、python research/sweep/check_partition.py fortyseven fortyeight、lean research/sweep/Fortyeight.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,956、項号32,479、制定時の条869、第7次以降の制定時項号946キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
