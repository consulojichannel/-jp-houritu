# 法譜　第169次の再検査

[第168次](ROUND168.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/3b4a75f1d41428fe7dcf00530c7f0aa1cb3eeff7/data/round169.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/3b4a75f1d41428fe7dcf00530c7f0aa1cb3eeff7/data/open169.bin) ／ [反例検査](audit169.py)

元260,046件のうち収録版112,636件、制定時限定4,997件、未確定142,413件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[日本国憲法の改正手続に関する法律施行令XML](https://laws.e-gov.go.jp/api/2/law_data/422CO0000000135_20261031_508CO0000000337?response_format=xml&law_full_text_format=xml)を加工。10表の上欄35、中欄19、下欄41件と表外25件を照合。自令95件、[親法](https://laws.e-gov.go.jp/api/2/law_data/419AC1000000051_20261031_508AC1000000073?response_format=xml&law_full_text_format=xml)25件。個別適用は未判定。

- 753522・753539・753543・753547・753554は元規定の「法」が置換部分の直前に残る。置換後の第62条第4項は親法。施行令第62条は1項のみ。5件とも逆置換で復元した。
- 753500・753644・753657は第103条の第1項の表と第2項の第2・第4の表にある同文の下欄。各文の開始位置は353・14008・14438。第42条第1項第3号に残る「法」を継承するため、法第33条第2項を指す。
- 第103条の文要素は248件で改行分割では571行。単純な行番号では18位置が配列外になるため、文要素ごとの実文字数を累積し全120件で元位置と所属項を確認した。

改変1,200件を拒否。本文LRU上限24MiB。差分生成1.332秒、0ヒット3ミス。無効時1.3061秒とSHA256一致。統合15.822秒、4ヒット10ミス、上限超過1件。反例検査0.737秒、4ヒット3ミス。模擬変更6件を再計算し114件再利用、全件と一致。

未確定一覧 SHA256 `2b7bd29b189f98cb80ddf0d36e5795eef2da9a7f4ed856c4f4028fdfcad0dbac`
