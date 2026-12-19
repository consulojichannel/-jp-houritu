# 法譜　第20次の再検査

[第19次](NINETEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/4e1733a016722cdd39bf18d82fe1363d89928cd8/data/twenty.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/4e1733a016722cdd39bf18d82fe1363d89928cd8/data/open20.bin) ／ [反例検査](audit20.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先81,843（存在81,814、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,108、未確定204,468。後二者の収録先IDは空。前次205,667から区画順に273、94、103、65、44、620、0の計1,199を分離。今回の追加は全て収録版の参照先。

## 並列指定と細分を分ける

- [277226](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-277226)・277227。放射性医薬品の製造及び取扱規則15条の表は、[2020年版](https://laws.e-gov.go.jp/api/2/law_data/336M50000100004_20200401_502M60000100063?response_format=xml)と[2021年版](https://laws.e-gov.go.jp/api/2/law_data/336M50000100004_20210401_502M60000100063?response_format=xml)で5条2項1号ヘを併記。旧ヘの文は新トと一致し新ヘに「作業室」はない。両IDが直接指定する2条1項6号と5条1項3号にはそれぞれ同語がある。確認をこの2件に限定し、併記ヘの移動は未確定。トに補正しない。
- 129418・129419・129421・129422。道路運送法施行規則の[2022年10月版](https://laws.e-gov.go.jp/law/326M50000800075/20221001_504M60000800071#Mp-At_33)と[2023年4月版](https://laws.e-gov.go.jp/law/326M50000800075/20230401_505M60000800031#Mp-At_33)で、6条1項の旧8～11号と新10～13号は番号・空白を除いて細目まで全文一致（各68・159・46・29字）。21～23条2項3号の番号は更新されたが33条の読替4箇所は旧番号を維持。改正原本と適用条件の確認待ち。非加算。
- 748411ほか17件では、後続改正と給付条件等を掲載抄25箇所と対照。[平成12年法律18号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/h147018.htm#CA00574)と[平成19年法律30号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/16620070423030.htm#DA01300)を含む。掲載先を独立した適用版と同一視しない。
- [残件](https://github.com/consulojichannel/-jp-houritu/blob/4e1733a016722cdd39bf18d82fe1363d89928cd8/data/open20.bin)はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。「今回の二群外」38,806件は作業区分を分離し、初回の保留理由と確認事項を併記。通常204,095、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補590は内数。検証不能認定0。

ルートで python research/sweep/twenty.py、python research/sweep/webtwenty.py、python research/sweep/audit20.py、python research/sweep/check_partition.py nineteen twenty、lean research/sweep/Twenty.lean を実行。道路運送法施行規則は[2版のURL・ハッシュ](transport20.json)から版ID.xmlの名で保存し、python research/sweep/transport20.py 保存フォルダ を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条23,516、項号22,239、制定時の条821、第7次以降の制定時項号807キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
