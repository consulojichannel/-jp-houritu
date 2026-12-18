# 法譜　第70次の再検査

[第69次](SIXTYNINE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/seventy.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/open70.bin) ／ [反例検査](audit70.py)

第3次から追跡した260,046件のうち収録版101,568件、制定時限定4,972件、未確定153,506件（通常153,133件と別枠373件）。初回293,419件では収録先130,522件（存在130,493、削除7、不存在候補11、資料・範囲保留11）、制定時限定9,391件、未確定153,506件。

第69次から収録版207件を追加。区画順に6、1、29、86、84、1、0件。59件の追補は未確定に残した。収録原文の出典を維持し、e-Gov法令API v2（PDL1.0）から直接取得して法譜で加工した以下の8件には版、取得日時、SHA256を記録した。

- 005733～005738は[健康保険法施行規則](https://laws.e-gov.go.jp/law/215M10000008036)134条の表中欄と93条の列挙全文が一致。90条の準用列も照合した。
- 028312は[学校教育法施行規則](https://laws.e-gov.go.jp/law/322M40000080011)179条の位置512。164条6項の証明書と[学校教育法](https://laws.e-gov.go.jp/law/322AC0000000026)123条の準用列を照合。位置156は別の読替。規則120～123条は削除。
- 001000は[商法](https://laws.e-gov.go.jp/law/132AC0000000048)756条2項。前項は739条2項を除いているため1項の損害賠償責任と照合した。

研究用コードは research/sweep の seventy.py、webseventy.py、audit70.py、check_partition.py sixtynine seventy。標準反例8件に加え、別法、別位置、除外項、隣の条の4件を原文で反証。Seventy.lean はLean 4.12.0で収録条33,724、項号35,013、制定時の条1,017、制定時項号1,124キーの所属を検査した。解釈や個別適用、抽出精度は証明の対象外。
