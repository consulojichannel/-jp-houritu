# 法譜　第25次の再検査

[第24次](TWENTYFOUR.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/twentyfive.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/1832b2f4744272a7cfc71d82fa1c8501c77aff09/data/open25.bin) ／ [反例検査](audit25.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先88,085（存在88,056、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,280、未確定198,054。後二者の収録先IDは空。前次199,192から区画順に630、261、99、39、53、56、0の計1,138を分離。収録版1,085と制定時53を区別した。

- [092519](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-092519)では公職選挙法86条の3第2項の「前条」をXML順で特定。前条7項4号の除外と引用中の「前項」を区別した。360660では「同条」が126条の24、「前条」が126条の25を指すため置き換えていない。367323では128〜135条の準用と128〜130条の読替範囲が重なる。範囲内199件のうち読替経路が重なる12件を重複加算していない。
- [248911](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-248911)ほか53件の[平成24年法律63号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#CA00379)の照合は制定時限定。[本文のハッシュと座標](acts25.json)。
- 財務省の新旧対照表と成立文で引用元を照合した191257・191405では、平成12年法律13号附則19条の後の段落追加時点を保留。652132の後補も独立加算せず、掲載側と改正法を分けて記録した。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常197,681と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/twentyfive.py、python research/sweep/webtwentyfive.py、python research/sweep/audit25.py、python research/sweep/check_partition.py twentyfour twentyfive、lean research/sweep/Twentyfive.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条25,102、項号24,350、制定時の条823、第7次以降の制定時項号812キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
