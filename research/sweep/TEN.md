# 法譜　第10次の再検査

[第9次](NINE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/ten.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/open10.bin) ／ [制定資料](acts10.json) ／ [反例検査](audit10.py)

2026-12-14の固定887,430行のうち、初版未解決293,419行を同じIDで追跡。累計で収録先69,103（存在69,074、削除7、不存在候補11、資料・範囲保留11）。制定時のみ6,107、未確定218,209。後二者の224,316行は収録先IDなし。

第9次の219,155行から7区画順に268、10、48、104、270、246、0を追加。合計946のうち収録572、制定時374。第4区画の[173207](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-173207)等104件は元抽出附則0を保存。起点の附則明記、列挙の接続語、元本文位置、衆議院制定資料の附則と指定項号を照合して附則1に再構成。うち11列で同条の項の省略表記を確認し、補った条番号を原文に混ぜない。収録先IDは空欄。

open10.bin は gzip JSON。未確定キーはJP261214-の後の十進番号（先頭ゼロなし）。区画番号と理由、方法と再開条件の区画番号−1、sweep番号別の同IDから試行と元位置を引く。追補に[年度別XML](annual-tax-sources.json)13版の316件（前回35、追加281）を収録。元版、位置、SHA256、条項号を照合し、収録外の旧版として保留。第7区画の参議院資料113件は指定箇所や改正指示の確認に限定。他の資料と重なるIDは同じ行に集約。検証不能認定0。調査手法の未対応と通信失敗は再開対象。

ルートで `python research/sweep/ten.py`、`python research/sweep/webten.py`、`python research/sweep/audit10.py`、`lean research/sweep/Ten.lean`。版・項号・同名異法・附則誤帰属等8反例を拒否。Lean 4.12.0終了0。収録条21,652、項号20,094、制定時の条665、第7次以降の制定時項号539キーの配布表への所属を確認。原文抽出や解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
