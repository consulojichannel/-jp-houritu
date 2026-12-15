# 法譜　第193次の再検査

[第192次](ROUND192.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/c5f01f39ed8d186a36f5416de4a6f3838d1648c3/data/round193.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/c5f01f39ed8d186a36f5416de4a6f3838d1648c3/data/open193.bin) ／ [反例検査](audit193.py)

元260,046件のうち収録版114,369件、制定時限定4,997件、未確定140,680件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[投資信託財産の計算に関する規則](https://laws.e-gov.go.jp/api/2/law_data/412M50000002133_20250625_507M60000002062?response_format=json&law_full_text_format=xml)第62条の表を加工。上欄21件、中欄13件、下欄17件を確認。規則21件、投資信託及び投資法人に関する法律26件、宅地建物取引業法1件、不動産特定共同事業法3件。個別適用は未判定。

- 581905は第58条第7項の投資信託契約。直前の「法」が残るため法第3条から法第47条への読替。別項の「令第三条」を除外。
- 581902は第58条第1項第25号の二つの置換を両順で再生し、288字から429字へ変化。元の文も逆順で復元。不動産特定共同事業法第2条第7項の定義と照合。
- 581859は[改正履歴](https://laws.e-gov.go.jp/api/2/law_revisions/412M50000002133)の取得9版で「、委託者報酬その他」が第62条に各1回、第46条第2項に各0回。581896は平成13年法律第117号附則第11条の独立版待ち。両件とも未確定。

改変510件を拒否。LRU上限24MiB。統合19.2863秒、4ヒット8ミス。模擬変更6件再計算・45件再利用で全件と一致。

未確定一覧 SHA256 `58ead83ad4fe7537baf88b1fdbf6f374bc96ca65b4224af80a43f904af6c66ba`
