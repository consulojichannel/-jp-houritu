# 法譜　第69次の再検査

[第68次](SIXTYEIGHT.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/sixtynine.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/201c0d5e20e210c37e3adeb3f04cd4976f2c5b19/data/open69.bin) ／ [反例検査](audit69.py)

第3次から追跡した260,046件のうち、収録版101,361件、制定時限定4,972件、未確定153,713件（通常153,340件と別枠373件）。初回293,419件では収録先130,315件（存在130,286、削除7、不存在候補11、資料・範囲保留11）、制定時限定9,391件、未確定153,713件。

第68次から収録版831件と制定時限定24件を確認した。区画順に787、2、26、15、24、1、0件。436384の旧5号は改正時点の確認待ち。140013も原文の一字を除去すると照合結果が変わるため未確定を維持した。

004420と004481は[健康保険法施行令](https://laws.e-gov.go.jp/law/215IO0000000243)の引用元に加え、[健康保険法](https://laws.e-gov.go.jp/law/211AC0000000070)の本則34条1項と当初附則8条の3の2第1項をそれぞれ確認。005541は同法施行規則134条2項の準用で40条1項と41条1項を区別。3件はe-Gov法令API v2（PDL1.0）のXMLを法譜で加工し版、取得日時、SHA256を記録した。既存の一括XMLと制定資料に基づく記録は従来の出典を維持した。

research/sweep の sixtynine.py、websixtynine.py、audit69.py、check_partition.py sixtyeight sixtynine をPythonで実行。反例8件を拒否。Sixtynine.lean はLean 4.12.0で収録条33,703、項号34,986、制定時の条1,017、制定時項号1,124キーの所属を検査した。解釈や個別適用、抽出精度は証明の対象外。
