# 法譜　第198次の再検査

[第197次](ROUND197.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/201c0d5e20e210c37e3adeb3f04cd4976f2c5b19/data/round198.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/201c0d5e20e210c37e3adeb3f04cd4976f2c5b19/data/open198.bin) ／ [反例検査](audit198.py)

元260,046件のうち収録版114,634件、制定時限定4,997件、未確定140,415件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[平成31年政令第155号](https://laws.e-gov.go.jp/api/2/law_data/431CO0000000155_20220401_504CO0000000006?response_format=json&law_full_text_format=xml)第7条の表を加工。上欄2件、下欄21件の参照先を確認。収録版間の同時点適用は未判定。

- 844560は第3行上欄の2行結合と第5行への罫線の連続を確認。職業安定法第41条第1項の「、同項」を置き換えると「第三十六条第一項」が1回から2回になる。
- [平成30年政令第251号](https://laws.e-gov.go.jp/api/2/law_data/430CO0000000251_20200401_000000000000000?response_format=json&law_full_text_format=xml)への参照は9件。同令第2条・第3条各第2項は建設労働法第44条、第4条・第5条各第2項は港湾労働法第23条を指定。表全体で建設労働法5件、港湾労働法2件。844579は読点を含めると中欄の一致が2回から1回に絞られる。
- 労働者派遣法第61条の6件は第4号に限定。平成30年法律第71号附則第7条・第8条の前段と後段を指す30件は独立本文未取得のため未確定に残した。

改変230件を拒否。LRU上限24MiB。統合20.5622秒、5ヒット11ミス。模擬変更6件再計算・17件再利用で全件と一致。

未確定一覧 SHA256 `02cef6d6823e83bf9ce1678a55f17379b88f394d3c7d875606719c45c2e97a66`
