# 法譜　第68次の再検査

[第67次](SIXTYSEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/sixtyeight.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/24ea67e9df504a4864e818755261f6109e5fc8b6/data/open68.bin) ／ [反例検査](audit68.py)

初回293,419行の内訳は収録先129,484（存在129,455、削除7、不存在候補11、資料・範囲保留11）、制定時のみ9,367、未確定154,568。第3次の元対象260,046件では収録版100,530、制定時限定4,948、未確定154,568（通常154,195と別枠373）。第67次から収録版422件、制定時限定18件。区画順に338、1、32、48、18、3、0件。追補34件は未確定に残した。

[健康保険法施行規則](https://laws.e-gov.go.jp/law/215M10000008036)の004694は24条の3第1項の様式読替。005801・005812・005823は134条3～5項に同じ48条2項の除外がある。証書名と原位置で区別し、48条3項の準用除外と区別した。4件はe-Gov法令API v2（PDL1.0）から取得したXMLを法譜で加工。各詳細に版・取得日時・SHA256を記録。既存の一括XMLと制定資料の由来は維持した。適用時点や個別の法的効果は判定していない。

再検証には research/sweep の sixtyeight.py、websixtyeight.py、audit68.py、check_partition.py sixtyseven sixtyeight をPythonで実行。反例8件を拒否。Sixtyeight.lean はLean 4.12.0で収録条33,633、項号34,913、制定時の条1,013、制定時項号1,120キーの所属を検査する。解釈や抽出精度は証明範囲外。
