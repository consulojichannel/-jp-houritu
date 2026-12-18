# 法譜　第67次の再検査

[第66次](SIXTYSIX.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/sixtyseven.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/6a2bc8bff4ba9eeb5636703a92f6388bcc6b518f/data/open67.bin) ／ [反例検査](audit67.py)

初回未解決293,419行のうち収録先129,062（存在129,033、削除7、不存在候補11、資料・範囲保留11）、制定時のみ9,349、未確定155,008。第66次から収録版440件、制定時限定37件を確認。区画順に344、1、47、46、37、2、0件。第3次の元対象260,046件では収録版100,108件、制定時限定4,930件、未確定155,008件。通常154,635件と別枠373件を含む。

[健康保険法の指定版](https://laws.e-gov.go.jp/law/211AC0000000070/20261001_507AC0000000087) はe-Gov法令API v2から取得し、PDL1.0に基づき加工。002762は145条6項から132条2項の読替原語を経て129条3項へ、002340は29条の前項から7条の39第1項へ、002863は160条14項の国庫補助額の列挙から153条へ照合した。これら3件にはAPI出典・取得日時・XMLのSHAを付した。ほかの資料は従来の固定版と制定原文。37件の制定時確認は現行の適用を示さない。

ルートで python research/sweep/sixtyseven.py、python research/sweep/websixtyseven.py、python research/sweep/audit67.py、python research/sweep/check_partition.py sixtysix sixtyseven、lean research/sweep/Sixtyseven.lean を実行。反例8件を拒否。Lean 4.12.0で収録条33,581、項号34,842、制定時の条1,009、制定時項号1,115キーの所属を確認。抽出・解釈・適用時点は証明対象外。
