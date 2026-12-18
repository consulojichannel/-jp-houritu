# 法譜　第7次の原文・版と保留根拠の照合

[前段](SIX.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1b29570820ff06280b4abd3f43fd3c31aa5af0ed/data/seven.bin) ／ [残件と再開条件](https://github.com/consulojichannel/-jp-houritu/blob/1b29570820ff06280b4abd3f43fd3c31aa5af0ed/data/open7.bin) ／ [追加制定資料](acts7.json) ／ [反例検査](audit7.py)

2026-12-14の固定した887,430行のうち初版未解決293,419行。累計で収録先60,773（存在60,744、削除7、不存在候補11、資料・範囲保留11）。制定時のみ5,565の先IDは空欄。未確定227,081。両者の合計232,646は収録版の先IDなし。

第6次からの236,161行を7区画と旧法別記13行で重複なく照合。追加9,080行のうち第1〜7区画は2,279、549、2,384、852、92、2,032、892。収録版8,117、制定時のみ963。うち第7区画の881は従来の掲載先記録に制定附則の原文を追加し、11は定義範囲を再確認。掲載先は改正法のIDに流用しない。第5区画の旧法別記13のうち[236214](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-236214)と372306は[昭和60年法律105号附則16条1項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/10319851227105.htm#DA00627)、809483は[同108号附則16条1項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/10319851227108.htm)（検索語「新共済法第七十八条」）を照合。残る10は保留。制定時は実際の適用版を保証しない。

残件は通常226,702、附則掲載のみ154、名称内216、定義語保留8、構造保留1。open7.bin は gzip JSON。未確定のキーはJP261214-を除いた十進番号（先頭ゼロなし）。値は区画番号と当該行の保留理由。方法と再開条件の区画番号−1で照合内容を確認し、sweep番号別ファイルの同IDから元条・前後・位置を引く。今回理由149種の上位は中下欄以外24,414、原語複合・相対参照12,727、列挙・限定境界12,120。手法未対応や取得失敗は継続対象。検証不能の確定0。機械照合であり、全行の個別精読を意味しない。

ルートで `python research/sweep/seven.py`、`python research/sweep/webseven.py`、`python research/sweep/audit7.py`、`lean research/sweep/Seven.lean`。8つの反例（版、項、号、名称、同名異法、掲載先誤帰属、附則境界、制定時の項）を拒否。Lean 4.12.0終了0。収録条19,412、項号17,882、制定時の条632、追加の制定時項号372キーについて配布表への所属を確認。制定資料は今回146本、該当見出し・指定座標の部分索引。原文の抽出、参照先の推定や法的妥当性は証明対象外。
