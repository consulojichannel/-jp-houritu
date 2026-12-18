# 法譜　第110次の再検査

[第109次](ROUND109.md) ／ [累積差分](../../data/round110.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/711bebf79f9db3de648236119bdf79d7dfbcb8fb/data/open110.bin) ／ [反例検査](audit110.py)

元260,046件のうち収録版105,365件、制定時限定4,997件、未確定149,684件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）のXMLを加工。台帳作成時に両側58件を照合。追加で[149137・149154の版](https://laws.e-gov.go.jp/api/2/law_data/328AC0000000206_20260624_508AC0000000046?law_full_text_format=xml&response_format=json)と[087360の版](https://laws.e-gov.go.jp/api/2/law_data/325AC1000000100_20260903_508AC0000000027?law_full_text_format=xml&response_format=json)の正規化後の全文と参照位置を確認。

単独指定33件と範囲28件を照合。188348・189387・190724は前行下欄末尾の「同法」を次行上欄につなぐ読みを棄却。各表の導入段落と上欄を直接照合し、188348は40条の3の3第22項1号と23項、他2件は66条の4第27項1号と28項に各行の中欄原語が各1回。25条の4第1項と第2項が異なる6件を含む34件は加算せず。個別適用は未判定。

本文LRU上限24MiB。照合2.168秒、0ヒット35ミス。無効時再計算2.032秒、全61件の根拠・順序一致。統合17.958秒、3ヒット135ミス、上限超過1件。独立検査1.184秒、10ヒット51ミス。

未確定一覧 SHA256 `aabe74da20aec2024a577b7627379780bd1c3a1f24ba473dd748d174648af754`
