# 法譜　第220次の再検査

[第219次](ROUND219.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/5614d5d2042fc251ecec7fc594c46efab023a2e4/data/round220.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/5614d5d2042fc251ecec7fc594c46efab023a2e4/data/open220.bin) ／ [反例検査](audit220.py)

元260,046件のうち収録版116,657件、制定時限定4,997件、未確定138,392件（別管理373件を含む）。前回の149,675行を維持した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- [厚生年金保険法施行令第8条の6](https://laws.e-gov.go.jp/api/2/law_data/329CO0000000110_20261001_508CO0000000276?response_format=json&law_full_text_format=xml)から35件。厚生年金保険法の附則153ブロック中、改正法令番号のない当初附則を特定して30件を照合。本則第44条・第46条の5件と区別した。
- [防衛特別法人税に関する政令第19条](https://laws.e-gov.go.jp/api/2/law_data/507CO0000000134_20261211_508CO0000000105?response_format=json&law_full_text_format=xml)から33件。880831は縦結合の起点と罫線から上欄を復元。880875は租税特別措置法施行令第39条の18第23項と照合。880853は法人税法施行令第197条が一致したが、同じ版番号の旧収録XMLとAPIで第5条が異なり保留。
- [平成27年政令第343号第114条](https://laws.e-gov.go.jp/api/2/law_data/427CO0000000343_20261001_508CO0000000276?response_format=json&law_full_text_format=xml)から34件。811632は直前の附則第23条と並列の附則第23条の2。元の抽出値を保存。平成27年度の適用本文は未判定。

改変1,020件を拒否。LRU上限24MiB。統合17.642秒、1ヒット33ミス。模擬変更6件の再計算と96件の再利用で全件処理と一致。

未確定一覧 SHA256 `2f62847e81ed2b713262cc778398feb5067b48be3dd2c27d85c3e4b777339086`
