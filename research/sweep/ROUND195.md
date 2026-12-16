# 法譜　第195次の再検査

[第194次](ROUND194.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/c8a3cc220d43e7d58086c7ad5e96d14de66d3056/data/round195.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/c8a3cc220d43e7d58086c7ad5e96d14de66d3056/data/open195.bin) ／ [反例検査](audit195.py)

元260,046件のうち収録版114,481件、制定時限定4,997件、未確定140,568件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[厚生年金保険法施行令](https://laws.e-gov.go.jp/api/2/law_data/329CO0000000110_20261001_508CO0000000276?response_format=json&law_full_text_format=xml)第8条の5と[厚生年金保険法](https://laws.e-gov.go.jp/api/2/law_data/329AC0000000115_20261201_507AC0000000074?response_format=json&law_full_text_format=xml)を加工。表外5件、上欄13件、中欄15件、下欄27件の引用先を確認。両版の同時点適用は未判定。

- 法の当初附則56件、法本則第46条第1項2件、令本則第8条の5第3項2件。164748・164790は「同令」の指定。直後に現れる附則第11条の2は法の附則を指す。
- 164726・164727・164744・164750・164773・164786・164792は列挙の起点にある附則指定を確認。元の抽出値0を保持し、参照先は当初附則として記録。
- 第4項の表は法附則第13条の各項を対象とする。第5項の表で指定される第13条の2・第13条の3とは区別した。

改変600件を拒否。LRU上限24MiB。統合21.533秒、2ヒット4ミス。模擬変更6件再計算・54件再利用で全件と一致。

未確定一覧 SHA256 `e5d5d896b0d9ebc0c058f5cd067e52e6cfda01123e8ed5749b672afe90134284`
