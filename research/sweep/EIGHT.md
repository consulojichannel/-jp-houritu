# 法譜　第8次の再検査

[第7次](SEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/eight.bin) ／ [保留・追補](https://github.com/consulojichannel/-jp-houritu/blob/2a2466966f20cfa927bc128937be44536fc1866f/data/open8.bin) ／ [追加制定資料](acts8.json) ／ [反例検査](audit8.py)

2026-12-14の固定887,430行の内数、初版未解決293,419行を追跡。累計で収録先66,685（存在66,656、削除7、不存在候補11、資料・範囲保留11）。制定時のみ5,621は先IDなし。未確定221,113。収録先IDなし計226,734。

第3次後260,046を起点に、第4次2,628と追補3,631、第5次7,840、第6次9,786、第7次9,080を差し引いた227,081行。今次追加5,968行は7区画の順で771、263、1,531、2,164、56、1,183、0。収録版5,912、制定時のみ56。第4区画の既報6件は元位置・両版が一致し今回1度だけ計上。第2区画の既報20件は未確定に維持。011476、名称内216、定義語保留8、附則掲載先のみ154を含む別記379、通常220,734。

open8.bin は gzip JSON。未確定のキーはJP261214-を除いた十進番号（先頭ゼロなし）。値は区画番号と当該行の保留理由。方法と再開条件の区画番号−1で試行と不足資料を確認し、sweep番号別ファイルの同IDから元条・前後・位置を引く。追補は後続改正49（指定本文一致25、差異18、指示のみ6）、旧版23、改正抄10。例は[180828](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-180828)。掲載や部分一致だけでは母法の適用版を特定できない。手法未対応・取得失敗を含む保留は調査継続対象で検証不能確定0。行別の機械照合と個別精読を区別する。

ルートで `python research/sweep/eight.py`、`python research/sweep/webeight.py`、`python research/sweep/audit8.py`、`lean research/sweep/Eight.lean`。版・項号・名称・同名異法・附則誤帰属等8反例を拒否。Lean 4.12.0終了0。収録条21,021、項号19,323、制定時の条642、第7次以降の制定時項号384キーについて配布表への所属を確認。原文抽出・推定・適用時点・法的効果は証明対象外。
