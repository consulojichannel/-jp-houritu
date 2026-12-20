# 法譜　第71次の再検査

[第70次](SEVENTY.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/seventyone.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/6b04d1ebc1de8ba1f6ce4f0378eefba1c4b312f8/data/open71.bin) ／ [反例検査](audit71.py)

第3次から追跡した260,046件は収録版101,653件、制定時限定4,972件、未確定153,421件（通常153,048件と別枠373件）。初回293,419件は収録先130,607件（存在130,578、削除7、不存在候補11、資料・範囲保留11）、制定時限定9,391件、未確定153,421件。

第70次から収録版85件を追加。区画順に16、1、12、49、0、7、0件。旧船員保険法58件は改正直前の原文と定義の適用範囲が未確定のため追補のみ。

[租税特別措置法](https://laws.e-gov.go.jp/law/332AC0000000026)24件はe-Gov法令API v2（PDL1.0）のXMLを法譜で加工し、版・取得日時・SHA256を記録。191997と192071は第70条の7の5第22項と第70条の7の6第23項の別表現で、それぞれ第3項の準用先が異なる。表の16件は各行の第1列で文の先頭から位置を再計算した。192154は第70条の7の8第11項の読替と同条第18項の準用範囲を照合した。既存の一括取得資料は従来の出典を維持した。

research/sweep の seventyone.py、webseventyone.py、audit71.py、check_partition.py seventy seventyone をPythonで検査。標準反例8件に加え、原文の対応する2表で参照条16件と項10件の入れ替えを拒否。Seventyone.lean はLean 4.12.0で収録条33,738、項号35,042、制定時の条1,017、制定時項号1,124キーの所属を検査した。解釈や個別適用、抽出精度は証明の対象外。
