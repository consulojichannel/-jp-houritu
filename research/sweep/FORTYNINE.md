# 法譜　第49次の再検査

[第48次](FORTYEIGHT.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/fortynine.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/open49.bin) ／ [反例検査](audit49.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先119,568（存在119,539、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,862、未確定164,989。後二者の収録先IDは空。前次165,552から区画順に75、143、19、213、10、103、0の計563を分離。収録版546と制定時17を区別した。

第2区画のうち12件は平成30年政令251号の読替表にある「働き方改革推進法」の定義と[平成30年法律71号附則7条1項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19620180706071.htm#DA00302)（840315・840318）、[同8条1項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19620180706071.htm#DA00305)（10件）を照合した。第48次で保留した親文の位置と表内の対応位置は同じXML文字を指す。各組で元版・先番号・附則・条項号・出典・制定資料のSHA256が一致した。親文側12 IDのみ今回計上し、参照先IDは空欄のまま。表内の別IDを独立の証拠に数えず、適用時点を留保した。

「同法」の指示先は括弧の内外で比較した。388828は瀬戸内海環境保全特別措置法12条の6第1項の「栄養塩類管理計画」、455785は日本国有鉄道改革法11条2項の「承継法人」を確認。558996は置換前の検察官の俸給等に関する法律3条1項の「準則」を確認し、置換後の独立行政法人通則法との混同を防いだ。比較先に条がないことだけで採否を決めていない。

第5区画の旧道路運送法などの補証8件は別に記録し、追加計上していない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常164,616と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/fortynine.py、python research/sweep/webfortynine.py、python research/sweep/audit49.py、python research/sweep/check_partition.py fortyeight fortynine、lean research/sweep/Fortynine.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条31,043、項号32,540、制定時の条872、第7次以降の制定時項号950キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
