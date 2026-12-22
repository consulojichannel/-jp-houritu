# 法譜　第11次の再検査

[第10次](TEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/eleven.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/ea0b37a56470a8f136c9718f299029f65df7defd/data/open11.bin) ／ [制定資料](acts11.json) ／ [反例検査](audit11.py)

2026-12-14の固定887,430行のうち初回未解決293,419行を同じIDで追跡。収録先70,473（存在70,444、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,254、未確定216,692。後二者の222,946行は収録先IDなし。

第10次の218,209から7区画順に117、647、549、67、14、123、0を追加。合計1,517のうち収録1,370、制定時147。第4区画67件は元抽出附則0を保持し、附則の明示と列挙の接続、原文位置、衆議院制定資料で附則1を再構成。同条の項の省略8件は原文を改変せず追跡。[再構成検査](trace_reconstruction.py)で前次と合わせ171件を確認し、反例5件を拒否。

open11.bin は gzip JSON。未確定キーはJP261214-の後の十進番号（先頭ゼロなし）。区画番号と理由、方法と再開条件の区画番号−1、初回同IDから試行と元位置を引く。通常216,319、別記373（附則掲載先のみ148、名称内216、定義語8、構造保留011476）。別記35件には議決・改正操作等の証拠を追記。例は[017789](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-017789)。採決記録だけでは改正後の指定項号や適用版を確定できない。追補は前次分と合わせ497 IDで残件の内数。検証不能認定0。

ルートで python research/sweep/eleven.py、python research/sweep/webeleven.py、python research/sweep/audit11.py、python research/sweep/trace_reconstruction.py、lean research/sweep/Eleven.lean。版・項号・同名異法・附則誤帰属等の反例8件を拒否。Lean 4.12.0終了0。収録条21,827、項号20,321、制定時の条687、第7次以降の制定時項号594キーの配布表への所属を確認。原文抽出や解釈・適用時点・法的妥当性は証明対象外。全行を個別に精読したものではない。
