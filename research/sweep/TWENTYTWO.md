# 法譜　第22次の再検査

[第21次](TWENTYONE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/24ea67e9df504a4864e818755261f6109e5fc8b6/data/twentytwo.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/24ea67e9df504a4864e818755261f6109e5fc8b6/data/open22.bin) ／ [反例検査](audit22.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先85,153（存在85,124、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,109、未確定201,157。後二者の収録先IDは空。前次203,661から区画順に979、805、55、48、83、534、0の計2,504を分離。収録版2,504と制定時0を区別した。

- 準用元から参照先を直接引き継げない[25件の対照](switch22.json)。元版、条、項、確認句、先版、条、項、号、両版XMLのSHA256の順。python research/sweep/switch22.py laws.zip で版ID/版ID.xmlを格納した一括XMLと再照合できる。[092800](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-092800)では公職選挙法216条1項の除外対象に注意。223961は「森林法」の末尾一字から別法を引かず、同法12条3項の前条をXML順で確認。
- 平成29年法律52号の施行と経過措置の期限を区別。令和4年政令326号の御署名原本は国立公文書館の年次一覧と件名だけでは特定できず、再調査を要する。追補590は残件の内数。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常200,784と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentytwo.py、python research/sweep/webtwentytwo.py、python research/sweep/audit22.py、python research/sweep/check_partition.py twentyone twentytwo、lean research/sweep/Twentytwo.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条24,288、項号23,206、制定時の条822、第7次以降の制定時項号808キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
