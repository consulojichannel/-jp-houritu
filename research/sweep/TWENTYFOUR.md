# 法譜　第24次の再検査

[第23次](TWENTYTHREE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e13018760e085290f074f22832496ab6616a4520/data/twentyfour.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/e13018760e085290f074f22832496ab6616a4520/data/open24.bin) ／ [反例検査](audit24.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先87,000（存在86,971、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,227、未確定199,192。後二者の収録先IDは空。前次200,170から区画順に508、207、69、102、72、20、0の計978を分離。収録版921と制定時57を区別した。

- [539036](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-539036)では防災街区整備の施行令38条1項の名指す都市再開発法施行令34条を区別。005409では健康保険法施行令44条6項の除外対象が43条の2第1項2号・4号で、同項1号と区別した。6区画目は36,069件から20件を分離して36,049件。旧版追補316件を独立に加算していない。
- [332089](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-332089)ほか57件は[昭和33年法律129号の制定文](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/02819580501129.htm#CA00026)に限定。[照合情報](acts24.json)。
- [706430](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-706430)ほか計20件の追補。省令3条の原語と7条の指示は2016年版で原語だけ、2018年版で両方、2022年版で3条削除・指示残存。[平成30年法律45号附則12条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/19620180613045.htm#DA00528)の置換先3か所に20件の指定がある。そのうち8件は新48・119・136条の対応する項で元の条項も確認。旧48条は95条へ移動。適用時点と法律の対応版は未確定のため残件に含む。
- 再現には[版ID・SHA256・位置](energy24.json)を参照。e-Govの `https://laws.e-gov.go.jp/api/2/law_data/版ID?response_format=json&law_full_text_format=xml` の law_full_text をBase64復号し版ID.xmlで保存。収録版は一括XMLを利用。同じ場所に衆議院の19620180613045.htmを原バイトで保存し、python research/sweep/energy24.py 保存先 を実行。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常198,819と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentyfour.py、python research/sweep/webtwentyfour.py、python research/sweep/audit24.py、python research/sweep/check_partition.py twentythree twentyfour、lean research/sweep/Twentyfour.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条24,702、項号23,843、制定時の条823、第7次以降の制定時項号812キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
