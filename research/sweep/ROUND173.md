# 法譜　第173次の再検査

[第172次](ROUND172.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/f6bbc64ea18bb4d0c0d80a156f6eba9b3a99ecb9/data/round173.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/f6bbc64ea18bb4d0c0d80a156f6eba9b3a99ecb9/data/open173.bin) ／ [反例検査](audit173.py)

元260,046件のうち収録版113,054件、制定時限定4,997件、未確定141,995件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[信託業法](https://laws.e-gov.go.jp/api/2/law_data/416AC0000000154_20260812_508AC0000000064?response_format=xml&law_full_text_format=xml)と[金融商品取引法](https://laws.e-gov.go.jp/api/2/law_data/323AC0000000025_20261130_505AC0000000079?response_format=xml&law_full_text_format=xml)のXMLを加工。上欄20、中欄31、下欄32件と表外4件を照合。信託業法86件、金融商品取引法1件。個別適用は未判定。

- 648585・648586は第24条の2の引用内に「信託業法」が残り、同法第26条第1項を指す。648587は引用が閉じた後の「同法第三十八条」で、金融商品取引法の読替えに戻る。「役員」は金融商品取引法第38条で1回、信託業法第38条で0回。
- 上欄20件の中欄原語は信託業法の指定条に存在し、信託法では一致なし。第63条第1項が除くのは第14条第2項で、表の第14条第1項は対象に残る。中欄31件中7件は原語が2回あり、同じ参照先であることを確認した。
- 648302は信託法第3条第3号に続く委託事務の除外で、信託業法第22条第3項を指す。

改変870件を拒否。本文LRU上限24MiB。差分生成1.691秒、0ヒット3ミス。無効時1.7531秒とSHA256一致。統合21.4774秒、4ヒット10ミス、上限超過1件。反例検査1.4899秒、4ヒット3ミス。模擬変更6件を再計算し81件再利用、全件と一致。

未確定一覧 SHA256 `26a6432245f6eaeba36cafaa8c171716420f0d3f608c6cb5aba0de9447d3359e`
