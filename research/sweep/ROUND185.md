# 法譜　第185次の再検査

[第184次](ROUND184.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/f6bbc64ea18bb4d0c0d80a156f6eba9b3a99ecb9/data/round185.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/f6bbc64ea18bb4d0c0d80a156f6eba9b3a99ecb9/data/open185.bin) ／ [反例検査](audit185.py)

元260,046件のうち収録版113,994件、制定時限定4,997件、未確定141,055件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[租税特別措置法施行令](https://laws.e-gov.go.jp/api/2/law_data/332CO0000000043_20261201_508CO0000000098?response_format=json&law_full_text_format=xml)第25条の12の3を加工。本文43件、表の上欄15件と下欄4件で収録版の参照先を確認。個別適用は未判定。

- 第18項の203947は読替えで削られる原文への参照。第22項の203981は所得税法第160条第3項第1号ロ。
- 第24項は導入部の条件の下で[所得税法施行令](https://laws.e-gov.go.jp/api/2/law_data/340CO0000000096_20261201_508CO0000000093?response_format=json&law_full_text_format=xml)を読み替える。204052～204054は同じ上欄の3規定。204080の第262条は第1項、第3～5項を照合し、第2項を含めなかった。
- 第26項の204098は第25条の9第13項で金額表現が4回、末尾の「と読み替える」まで含む指定が1回。第25条の8第17項への読替えと災害減免法第2条への挿入を再現し、元の「同法」と新しく挿入した「同法」を区別した。204097・204099では後者が租税特別措置法を指す。

改変620件を拒否。本文LRU上限24MiB。差分生成20.7784秒、7ミス、本文キャッシュ62ヒット1ミス。統合117.4912秒、2ヒット24ミス、上限超過1件。別処理のCPU負荷が高く速度比較には使わない。模擬変更6件を再計算し56件再利用、全件と一致。

未確定一覧 SHA256 `6433fe82b262c6ab5476d5e565533463e433fb8dc9d69fd77ab3fd9e479a57c7`
