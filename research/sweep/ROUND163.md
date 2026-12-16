# 法譜　第163次の再検査

[第162次](ROUND162.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/246ee93d122fd3b213fb46cca7df9c25fdd590ae/data/round163.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/246ee93d122fd3b213fb46cca7df9c25fdd590ae/data/open163.bin) ／ [反例検査](audit163.py)

元260,046件のうち収録版111,863件、制定時限定4,997件、未確定143,186件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）のXMLを加工。[薬機法施行規則](https://laws.e-gov.go.jp/api/2/law_data/336M50000100001_20261116_508M60000100156?response_format=xml&law_full_text_format=xml)の8表を照合。上欄39件、中欄59件、下欄34件、表外12件。自規則75件、[薬機法](https://laws.e-gov.go.jp/api/2/law_data/335AC0000000145_20260521_505AC0000000063?response_format=xml&law_full_text_format=xml)47件、[施行令](https://laws.e-gov.go.jp/api/2/law_data/336CO0000000011_20260501_507CO0000000362?response_format=xml&law_full_text_format=xml)22件。収録版における直結先の存在を確認。個別適用は未判定。

- 38件について上欄指定先の本文で中欄を一意に特定し、下欄に置換して逆に戻した。置換区間の直前に残る「令」を22件、「法」を16件で確認。273404は規則第32条柱書に残る「令」に続く第15条第1項。第6号の除外は柱書に及ばない。
- 276194・276302は規則第215条第1項の表内で法第50条第1号を引用し、276195・276303は規則第216条第1項に戻る。276014・276108・276221は規則第218条の2で原語が3回あり、いずれも法第52条第2項を参照する。
- 下欄の276189・276297は規則第224条第1項と第228条の5第1項で、医療機器と再生医療等製品を区別。276197・276198・276305・276306を含む6件について、法と令の両方に同番号の条がないことも確認した。

改変1,440件を拒否。本文LRU上限24MiB。差分生成1.5774秒、0ヒット4ミス。無効時1.5秒とSHA256一致。統合16.8133秒、5ヒット12ミス、上限超過1件。反例検査2.181秒、6ヒット4ミス。模擬変更6件を再計算し138件を再利用。全件再計算と一致。

未確定一覧 SHA256 `6054496c05cba2bcc5030b9077eed346d51566398ce5cfbd271ef0a608ae6b6b`
