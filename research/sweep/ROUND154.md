# 法譜　第154次の再検査

[第153次](ROUND153.md) ／ [累積差分](../../data/round154.bin) ／ [未確定](https://github.com/consulojichannel/-jp-houritu/blob/b73f84ee543c64df97fe3e352ed38e819dfdff56/data/open154.bin) ／ [反例検査](audit154.py)

元260,046件のうち収録版110,478件、制定時限定4,997件、未確定144,571件（別管理373件を含む）。

[出典 e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)（PDL1.0）のXMLを加工。[振替法](https://laws.e-gov.go.jp/api/2/law_data/413AC0000000075_20260521_504AC0000000048?response_format=xml&law_full_text_format=xml)第228条、第239条、第247条の3、第247条の2の3の各第2項の読替表を照合。上欄41件、中欄63件、下欄45件。収録版での参照位置に限る。

振替法71件、[会社法](https://laws.e-gov.go.jp/api/2/law_data/417AC0000000086_20260812_508AC0000000064?response_format=xml&law_full_text_format=xml)54件、[投信法](https://laws.e-gov.go.jp/api/2/law_data/326AC0100000198_20260812_508AC0000000064?response_format=xml&law_full_text_format=xml)18件、[資産流動化法](https://laws.e-gov.go.jp/api/2/law_data/410AC0000000105_20251001_505AC0000000053?response_format=xml&law_full_text_format=xml)6件。

第155条第1項で「同法」の先行する法名を読替え、逆置換で原文を復元した。588023～588026は投信法、588295は資産流動化法。中欄の開始位置はそれぞれ53字、52字前に移る。元の抽出位置は保持した。

588047・588316・588433の「第一号の一定の日」は第131条第1項第1号までを引用として確認した。588518～588520は共通の中欄で会社法第763条第10号の項表記が振替法第189条第3項と異なる。2016年4月、2019年12月、2021年3月、2025年6月、2026年5月、2027年4月の6版で差を確認し、3件を未確定に残した。

改変1,490件を拒否。本文LRU上限24MiB。差分生成1.7523秒、0ヒット5ミス。無効時1.7651秒とSHA256一致。統合20.081秒、6ヒット14ミス、上限超過1件。反例検査1.7818秒、8ヒット5ミス。位置検査で模擬変更6件を再計算し143件を再利用。全件再計算と一致。

未確定一覧 SHA256 `5db8fb84f535ecbdad781d69cc1a624ffcfac4c545a94bdbe9f32d2987c736cc`
