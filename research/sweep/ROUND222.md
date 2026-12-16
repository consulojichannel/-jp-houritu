# 法譜　第222次の再検査

[第221次](ROUND221.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/701f810a702a53e2c6604e2097d5288569b561a1/data/round222.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/701f810a702a53e2c6604e2097d5288569b561a1/data/open222.bin) ／ [反例検査](audit222.py)

元260,046件のうち収録版116,859件、制定時限定4,997件、未確定138,190件（別管理373件を含む）。前回の149,877行を維持した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- [租税特別措置法施行令第26条の20](https://laws.e-gov.go.jp/api/2/law_data/332CO0000000043_20261201_508CO0000000098?response_format=json&law_full_text_format=xml)の表内27件と表外7件。自令10件、法律24件。206102は第25項の置換範囲の直前に「法」が残るため、法律第41条の13の3第12項を指す。
- [水道法第31条](https://laws.e-gov.go.jp/api/2/law_data/332AC0000000177_20250701_507AC0000000051?response_format=json&law_full_text_format=xml)の34件。197310の「給水区域」は第15条第2項の「ただし、」で始まる第2文に1回。XMLのproviso属性が付く第3文にはない。197357～197359は上欄の縦結合と罫線から第24条の8第2項を確認。
- [自衛隊法施行規則第86条の30](https://laws.e-gov.go.jp/api/2/law_data/329M50000002040_20261016_508M60002000026?response_format=json&law_full_text_format=xml)の34件。171375・171408は上欄が見出しを含むと明記し、中欄の語句が見出しに各1回、本文に各0回。

改変1,020件を拒否。LRU上限24MiB。統合18.843秒、0ヒット18ミス。模擬変更6件の再計算と96件の再利用で全件処理と一致。

未確定一覧 SHA256 `bc286d94525047da700a4f4bb2a29276cccc1a3530a124735ad9c573696dea62`
