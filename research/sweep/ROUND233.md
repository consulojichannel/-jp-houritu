# 法譜　第233次の再検査

[第232次](ROUND232.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/round233.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/open233.bin) ／ [反例検査](audit233.py)

元260,046件のうち収録版117,735件、制定時限定4,997件、未確定137,314件（別管理373件を含む）。前回の150,799行を維持した。個別適用は未判定。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）を加工。

- 高年齢者等の雇用の安定等に関する法律第38条の28件。職業安定法3件と労働者派遣法25件を分離。358874は職業安定法第18条の2の読替。358920の「前条」は同じ読替表で指定した派遣法第30条の7から見た第30条の6。
- [法人税法施行令第200条](https://laws.e-gov.go.jp/api/2/law_data/340CO0000000097_20261211_508CO0000000094?response_format=json&law_full_text_format=xml)の28件。第146条の読替表から法人税法8件、地方法人税法4件、同令16件を確認。比較用保存版との差は本則第5条と末尾の改正附則にあり、法令全体の一致は認定しない。対象IDごとに両版の元位置、文、列と結合上欄を照合した。313414・313415は第6項第2号ロを継承する。
- 平成21年政令第296号第54条の別区画28件は旧版との接続待ち。[平成19年法律第30号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/16620070423030.htm)附則第71・72条の改正と準用を区別。747289の中欄「同法」を上欄の共済法に結び付ける候補は棄却した。

改変560件を拒否。LRU上限24MiB、証拠生成2.7185秒、2ヒット9ミス。模擬変更6件再計算・50件再利用で全件処理と一致。56件のキャッシュ循環入替で誤再利用0件。

未確定一覧 SHA256 `c9e5319d4a9543c11ccc6856a6f3bf6865c017082e9055c6fcb7ec5c92d6c790`
