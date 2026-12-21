# 法譜　第272次（限定統合・未公開）

[前次の未確定スナップショット](../../data/open271.bin) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/round272.bin) ／ [今回の未確定スナップショット](https://github.com/consulojichannel/-jp-houritu/blob/fe225c5470c2ca415bd6ee5b3d522a505b6ad6ca/data/open272.bin) ／ [採用19件](../../../egov_v2/local_ledger272/resolved452.tsv) ／ [保留38件](../../../egov_v2/local_ledger272/held453_454.tsv)

## 件数と保全

元260,046 IDを保全し、収録版119,826、制定時限定4,997、第271次確定57、第272次確定19、未確定135,147とした。合計は260,046。未確定135,147件の中に453・454の38 IDを含む。個別適用は未判定。

固定 `pending272.tsv` SHA-256: `11acd857af8c9e959916810c5406557322bbde14cbd8584b25d1983de7178813`。固定 `open272.bin` SHA-256: `9e702c6e12690ebddd839eb53aa37629ef0fa928083ecd0b80814906dc2918d9`。

## 452：採用

生成・比較を各1回実施。19 IDのうちmap16（上欄11、下欄5）、skip3（表外本文参照）。design452の定義境界、原語出現、同番号誤接続の反例を使い、表内外19件すべてを参照先確認済みとした。4出力の生成・比較SHAは一致し、`compare=True`。

要求版 `419CO0000000318_20261001_508CO0000000274` はcatalog版・sources.sqliteの実版と一致し、API原XML SHA-256は `924d6bc799c222e56a801af9fe8a124e16a565e2d395298525e954803df60515`。生成時/比較時のSQLiteは0/1から1/1。24MiB LRU上限でピーク5,186,292 B、miss 2。index処理26.756/12.661秒、launcher全体28.574/14.388秒。総RSSと同時プロセスを含む総メモリは未計測。入力内容だけを変える追加の差分再計算試験も未実施。

ログは `egov_v2/local_ledger271/runlogs/segment452-run01-generate.log` と `segment452-run02-compare.log`。

## 453：列位置のみ、全19 IDを保留

生成・比較は各1回で`compare=True`、出力4ファイルのSHA一致。生成はmap10（上欄9、下欄1）・表外9で、designの構造分布と一致した。797059 p=527は上欄rowspanの継続行で、物理2セル目を論理下欄とした。左詰めで中欄と誤認しない。

ただしdesign453.mdの日本語本文はファイル上すべて`?`に置換されていて読めず、表内外の参照先と同法の先行詞を支える証拠を確認できない。位置分類だけで解決扱いにせず、表内10・表外9の全19 IDをpendingに保持し、原担当の文字化け救済を待つ。要求版 `426CO0000000269_20141125_000000000000000` とAPI XML SHA-256 `8b0c5aa7cd9f8dddef20c1bd47406107216d79749c5fe0749609c0841210bc9d` はdesign記録・sources.sqliteで一致。

ログは `egov_v2/local_ledger271/runlogs/segment453-run01-generate.log` と `segment453-run02-compare.log`。

## 454：19 ID保留、再生成なし

生成・比較は各1回で`compare=True`となり、生成物自体は再現した。しかし出力はmap1・skip18であり、design454の第14条内19セルという独立構造説明と食い違う。自己比較の一致だけではこの差を解消しないため19 IDをすべてpendingに維持し、独立原因分析へ引き継ぐ。再生成は行わない。

要求版 `427CO0000000043_20230526_504CO0000000393` はcatalog版・sources.sqlite実版と一致、API原XML SHA-256は `482a73b76283da029311086059271f00004559521eeaab61887fcb5b4e20fafb`。生成時/比較時SQLiteは0/1から1/1。24MiB LRU上限でピーク4,118,340 B、miss 2。index処理4.362/5.725秒、launcher全体5.062/6.476秒。総RSSは未計測。

ログは `egov_v2/local_ledger271/runlogs/segment454-run01-generate.log` と `segment454-run02-compare.log`。

## 証明範囲・限界

第271次の分割Lean証明は別担当で通過。参照先証明は2条の根拠を別担当が補完中で、標準Round271.lean/round271.binは隔離証明担当へ委任した。この統合担当は生成していない。ここに記した生成比較は保存済みmap/skip/para/headersのバイト一致を確認したもので、全対象の個別適用や未観測の入力変更時キャッシュ再計算を証明するものではない。
