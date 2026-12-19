# 法譜　第46次の再検査

[第45次](FORTYFIVE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/fortysix.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/c3839f113aa172a04f2bcee222e89748a683a30c/data/open46.bin) ／ [反例検査](audit46.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先118,249（存在118,220、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,817、未確定166,353。後二者の収録先IDは空。前次166,755から区画順に168、0、34、65、107、28、0の計402を分離。収録版402と制定時0を区別した。

第2区画の665849・851、688158・160、708124・126は旧資料による追補のみ。[平成17年度7頁](https://www.mof.go.jp/about_mof/bills/162diet/sy170121sj.pdf#page=7)、[18年度5頁](https://www.mof.go.jp/about_mof/bills/164diet/sy1-1801e.pdf#page=5)、[19年度2頁](https://www.mof.go.jp/about_mof/bills/166diet/sy1-1901e.pdf#page=2)の国家公務員共済組合法99条1号・3号と各法案を照合。19年度の施行後の再掲は8頁から9頁に続く。法案の法律番号空欄を補わず、688158の長期給付・長期納付の差を残した。官報、正誤、適用版を確定していない。

第1・5区画で用語の定義を号内の2列に分け、単純な末尾の一致や旧法からの継承を排した。第5区画の別版資料61件と第7区画373件も解決数には加算していない。
同題名の経過措置政令3本のうち、448990・450022は原文93・116条の各表、716993・717357は元政令2条の定義に昭和61年政令54号が明記される。平成元年政令337号、平成6年政令348号への差替え、根拠削除、位置・番号変更を4件それぞれで拒否した。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常165,980と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/fortysix.py、python research/sweep/webfortysix.py、python research/sweep/audit46.py、python research/sweep/check_partition.py fortyfive fortysix、lean research/sweep/Fortysix.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,742、項号32,254、制定時の条869、第7次以降の制定時項号946キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
