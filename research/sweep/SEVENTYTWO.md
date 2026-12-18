# 法譜　第72次の再検査

[第71次](SEVENTYONE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/seventytwo.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/fd77fa5fded20e4fcede4b2b6617d5124ee46291/data/open72.bin) ／ [反例検査](audit72.py)

第3次から追跡した260,046件は収録版101,785件、制定時限定4,985件、未確定153,276件（通常152,903件と別枠373件）。初回293,419件は収録先130,739件（存在130,710、削除7、不存在候補11、資料・範囲保留11）、制定時限定9,404件、未確定153,276件。

第71次から収録版132件と制定時限定13件を追加。区画順に60、4、24、34、20、3、0件。追補7件は未確定に残した。822021は指定された改正後の74条3項を確認できず、別の表にある75条の4第2項を転用していない。

[土地改良法](https://laws.e-gov.go.jp/law/324AC0000000195)67件はe-Gov法令API v2（PDL1.0）のXMLを法譜で加工し、版・取得日時・SHA256を記録。第96条の4第1項の表では、60件を含む27行について中欄全文が上欄の各指定先に1回ずつ現れた。空白の上欄を継承する3・28・33・38行は上下の罫線で確認。第96条の3と第96条の4は末尾からも引用位置を再計算した。既存の一括取得資料と制定資料は従来の出典を維持した。

research/sweep の seventytwo.py、webseventytwo.py、audit72.py、check_partition.py seventyone seventytwo をPythonで検査。標準反例8件に加え、罫線を変えた8件で誤った上欄の継承を拒否。Seventytwo.lean はLean 4.12.0で収録条33,758、項号35,065、制定時の条1,021、制定時項号1,128キーの所属を検査した。解釈や個別適用、抽出精度は証明の対象外。
