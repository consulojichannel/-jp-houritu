# 法譜　第229次の再検査

[第228次](ROUND228.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1f00f5549277cb5dc2ae6847b7a8415f94ad4bdc/data/round229.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/1f00f5549277cb5dc2ae6847b7a8415f94ad4bdc/data/open229.bin) ／ [反例検査](audit229.py)

元260,046件のうち収録版117,467件、制定時限定4,997件、未確定137,582件（別管理373件を含む）。前回の150,518行を維持した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- [平成6年政令第348号第18条](https://laws.e-gov.go.jp/api/2/law_data/406CO0000000348_20220401_503CO0000000229?response_format=json&law_full_text_format=xml)の10件。494120・494127は同じ欄の「又は」「若しくは」で列挙された厚生年金保険法の当初附則。元の抽出値を保存し、参照先の区分と両方のXML位置を記録した。
- [租税特別措置法施行令第3条](https://laws.e-gov.go.jp/api/2/law_data/332CO0000000043_20261201_508CO0000000098?response_format=json&law_full_text_format=xml)の30件。第27項の表では原語の直前に残る「法」を確認した。第4項の「同法」は号ごとに異なり、200149は民法第668条を指す。
- [令和6年法律第58号第42条](https://laws.e-gov.go.jp/api/2/law_data/506AC0000000058_20251218_000000000000000?response_format=json&law_full_text_format=xml)の29件。872012は自法第42条、872013は同条で準用する独占禁止法第70条の3第3項。872018・872025・872031では各上欄の先頭行で正式名を確認した。

改変690件を拒否。LRU上限24MiB。統合5.279秒、0ヒット16ミス。模擬変更6件の再計算と63件の再利用で全件処理と一致。

未確定一覧 SHA256 `9353f407c2cba5dcc61cc12c5f28f036574adcee0a3b1513ee0c6182f750a042`
