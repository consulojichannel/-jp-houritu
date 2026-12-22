# 法譜　第223次の再検査

[第222次](ROUND222.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/b73f84ee543c64df97fe3e352ed38e819dfdff56/data/round223.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/b73f84ee543c64df97fe3e352ed38e819dfdff56/data/open223.bin) ／ [反例検査](audit223.py)

元260,046件のうち収録版116,955件、制定時限定4,997件、未確定138,094件（別管理373件を含む）。前回の149,979行を維持した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- [一般送配電事業託送供給等約款料金算定規則第30条](https://laws.e-gov.go.jp/api/2/law_data/428M60000400022_20261001_508M60000400074?response_format=json&law_full_text_format=xml)の33件。830156・830157・830163・830164は「法」に続く電気事業法への参照。残る29件は規則内の参照。830113と830114は同じ第11条第1項を指し、元の位置が異なる。
- [平成27年政令第343号第92条](https://laws.e-gov.go.jp/api/2/law_data/427CO0000000343_20261001_508CO0000000276?response_format=json&law_full_text_format=xml)の32件。自令6件、厚生年金保険法の本則23件と当初附則3件。811351は平成24年一元化法附則第35条第1項の独立版を確認できず保留。
- [国家戦略特別区域法第10条](https://laws.e-gov.go.jp/api/2/law_data/425AC0000000107_20261120_508AC0000000029?response_format=json&law_full_text_format=xml)の31件。785712の「同法第八条第二項」は構造改革特別区域法第18条第2項の引用内に1回。読替後の法令名でも同法第8条第2項と確認した。
  785674は第5条第7項で会議の定義の範囲を確認できず、785695は第29条第4項で中欄原語が一致せず保留。

改変960件を拒否。LRU上限24MiB。統合16.937秒、6ヒット12ミス。模擬変更6件の再計算と90件の再利用で全件処理と一致。厚生年金保険法のXML解析結果は版とSHAで区別し、34ヒット1ミス。再解析した全文と一致。

未確定一覧 SHA256 `b2cb962035924820c63b617c2069b1851376e308121799b23aa8ef891dd61409`
