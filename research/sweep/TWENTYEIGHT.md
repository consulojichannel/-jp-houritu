# 法譜　第28次の再検査

[第27次](TWENTYSEVEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/twentyeight.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/b0d2fd49c11638047fc58c595e15fd2f1b56258c/data/open28.bin) ／ [反例検査](audit28.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先94,041（存在94,012、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,508、未確定191,870。後二者の収録先IDは空。前次195,756から区画順に30、3722、22、74、1、37、0の計3,886を分離。収録版3,884と制定時2を区別した。

- 2班3,722件のうち、読替元3,711件の3,954出現を区別。本文3,795・ただし書92・号内67。ルビは読みを重ねず親文字で照合した。置換後の震災特例関係9件と制定時2件は別に検査した。
- 519610・519614 は制定時の[附則3条8号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/13619960614082.htm#DA00139)の定義と[38条1項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/13619960614082.htm#DA00295)の承継を対照し、別の改正文を除外した。収録版の存在には含めない。
- 置換直前に法令名が残る74件77出現と、法律・省令の20条2項が競合する26件を対照。97883の同文反復と240083・240099の本文とただし書を区別した。対照例は別に加算しない。
- 同名政令の反例は614903・614907。[平成14年政令292号](https://laws.e-gov.go.jp/law/414CO0000000292/20021101_000000000000000#Mp-At_4)第4条の位置293・635で第2条の語を置き換える。第2条の「第二条被共済者」と第4条の「第四条被共済者」は同名の平成11年政令105号の対応条にはともにない。題名だけの一致は使わない。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常191,497と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentyeight.py、python research/sweep/webtwentyeight.py、python research/sweep/audit28.py、python research/sweep/check_partition.py twentyseven twentyeight、lean research/sweep/Twentyeight.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条26,525、項号26,154、制定時の条839、第7次以降の制定時項号843キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
