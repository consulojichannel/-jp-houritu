# 法譜　第9次の再検査

[第8次](EIGHT.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ff945b6c551f7e0bd0b872e65eb3ec3dbb607500/data/nine.bin) ／ [未確定と追補](https://github.com/consulojichannel/-jp-houritu/blob/ff945b6c551f7e0bd0b872e65eb3ec3dbb607500/data/open9.bin) ／ [制定資料](acts9.json) ／ [反例検査](audit9.py)

2026-12-14の固定887,430行の内数、初版未解決293,419行。累計で収録先68,531（存在68,502、削除7、不存在候補11、資料・範囲保留11）、制定時のみ5,733、未確定219,155。後二者は収録先IDなし計224,888。011476を含む別記373、通常218,782。

第8次の221,113行から、7区画順に836、207、186、141、103、479、6を確認。合計1,958の内訳は収録1,846、制定時112。既報20は第2区画でのみ再検査。例は[177121](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-177121)。読み替えられる公庫令1条の「法」の定義と同令30・31条を確認。[砂糖消費税法](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/02219550630038.htm#CA00007)3件は制定時に限定。[883800](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-883800)は[参議院の成立法律143頁](https://www.sangiin.go.jp/japanese/joho1/kousei/gian/216/pdf/s0802160012160.pdf#page=143)の附則第5条冒頭を照合。適用時点は未確定。

open9.bin は gzip JSON。未確定のキーはJP261214-を除いた十進番号（先頭ゼロなし）。区画番号と理由に加え、方法と再開条件の区画番号−1で試行・不足資料を、sweep番号別ファイルの同IDから元条・前後・位置を引ける。追補では前回の33件を衆議院資料の該当アンカーに更新。後続改正等の27件と[882632](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-882632)など収録外の旧版35件を追記。旧版はXMLの版・SHA256と条項号を照合し、失効表示があるため先IDなしを維持。未対応構文・通信失敗は要調査。検証不能確定0。

ルートで `python research/sweep/nine.py`、`python research/sweep/webnine.py`、`python research/sweep/audit9.py`、`lean research/sweep/Nine.lean`。版・項号・同名異法・附則誤帰属等8反例を拒否。Lean 4.12.0終了0。収録条21,499、項号19,888、制定時の条646、第7次以降の制定時項号410キーについて配布表への所属を検査。原文抽出・推定・適用時点・法的効果は証明対象外。全行の個別精読を意味しない。
