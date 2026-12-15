# 法譜　第182次の再検査

[第181次](ROUND181.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/62b6401a855fe4ba3bd2d25605a9ee1cdc2e46ae/data/round182.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/62b6401a855fe4ba3bd2d25605a9ee1cdc2e46ae/data/open182.bin) ／ [反例検査](audit182.py)

元260,046件のうち収録版113,815件、制定時限定4,997件、未確定141,234件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）のXMLを加工。以下の68件で参照先の存在を確認。個別適用と読替えの結果は未判定。

- [水質汚濁防止法](https://laws.e-gov.go.jp/api/2/law_data/345AC0000000138_20260701_508AC0000000022?response_format=json&law_full_text_format=xml)第23条第1項の表で、353541は鉱山保安法第2条第2項本文。下欄58件は上欄・中欄の条件に対応する自法の適用除外規定。範囲内の番号を補って加算していない。
- [平成九年大蔵省令第二十一号](https://laws.e-gov.go.jp/api/2/law_data/409M50000040021_20260401_508M60000040011?response_format=json&law_full_text_format=xml)の前回残16件から中欄5件、下欄4件を確認。535262・535266では存続組合への準用を明記する政令第11条第2項を識別。535258・259・263・267は改正前の根拠不足、535300～302は字句差のため保留。

改変680件を拒否。水質汚濁防止法の検査に引用文から項号を復元する処理を追加し、同条内の差替え180件を拒否。本文LRU上限24MiB。差分生成2.744秒、0ヒット7ミス。無効時3.8219秒とSHA256一致。統合23.0131秒、8ヒット19ミス、上限超過1件。模擬変更6件を再計算、62件を再利用し全件処理と一致。

未確定一覧 SHA256 `4f8d0494fee9eef4254c70123683166ecf4986e06715ca4caefb7b1caefc268b`
