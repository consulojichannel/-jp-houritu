# 法譜　第170次の再検査

[第169次](ROUND169.md) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/round170.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/888b957815ead03b0d37f4deedef3656526ddacc/data/open170.bin) ／ [反例検査](audit170.py)

元260,046件のうち収録版112,753件、制定時限定4,997件、未確定142,296件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）の[廃棄物の処理及び清掃に関する法律施行規則XML](https://laws.e-gov.go.jp/api/2/law_data/346M50000100035_20260916_508M60001000025?response_format=xml&law_full_text_format=xml)を加工。3表の上欄38、中欄17、下欄36件と表外26件を照合。自規則107件、[親法](https://laws.e-gov.go.jp/api/2/law_data/345AC0000000137_20260916_508AC0000000043?response_format=xml&law_full_text_format=xml)10件。個別適用は未判定。

- 366892は台帳の直結号が親法第14条第5項第2号。原文の続きのイも同号のSubitem1第1番に一致し、ロを拒否した。
- 366814・366815は第6条の23第2項の冒頭の「法」を残し、引用が親法第9条の9第1項から同法第15条の4の3第1項に変わる。
- 366700・366701は第6条の8第2項第2号の「前条」に関する読替え。次の行の366702も同じ上欄を継承するが、中欄「令第五条の七」は第6条の8全体で0回。隣接条の一致を代用せず、366702は未確定に残した。
- 366702は[20160915版](https://laws.e-gov.go.jp/api/2/law_data/346M50000100035_20160915_428M60001000016?response_format=json&law_full_text_format=xml)、[20170515版](https://laws.e-gov.go.jp/api/2/law_data/346M50000100035_20170515_429M60001000008?response_format=json&law_full_text_format=xml)、[20200716版](https://laws.e-gov.go.jp/api/2/law_data/346M50000100035_20200716_502M60001000018?response_format=json&law_full_text_format=xml)、[20260401版](https://laws.e-gov.go.jp/api/2/law_data/346M50000100035_20260401_508M60001000010?response_format=json&law_full_text_format=xml)でも原語がない。初めの2版は文章で、後の2版は表で同じ読替えを指示する。2016年以前の改正文や正誤の追加確認が必要。

改変1,170件を拒否。本文LRU上限24MiB。差分生成1.0852秒、0ヒット3ミス。無効時1.076秒とSHA256一致。統合19.6768秒、4ヒット10ミス、上限超過1件。反例検査1.1581秒、4ヒット3ミス。模擬変更6件を再計算し111件再利用、全件と一致。

未確定一覧 SHA256 `2bd226abc71d93a39e47bcfa9087b5446a5c0ceb7fe6c86d192d45057aa8ca9a`
