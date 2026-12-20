# 法譜　第17次の再検査

[第16次](SIXTEEN.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/e6e1043891641788c4c5d91817b27dbb90c19081/data/seventeen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/e6e1043891641788c4c5d91817b27dbb90c19081/data/open17.bin) ／ [制定資料](acts17.json) ／ [反例検査](audit17.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先78,965（存在78,936、削除7、不存在候補11、資料・範囲保留11）、制定時のみ7,091、未確定207,363。後二者の収録先IDは空。前次208,542から区画順に225、29、78、237、202、408、0の計1,179を分離。収録版991、制定時188（衆議院10資料74箇所）。収録外旧版316は加算なし。

## 同名法令と引用範囲

- 同名11件は[法令番号と収録XMLの版](homonym17.json)で再検査。861515は短い抜粋で法令名の先頭が切れる。元条にある長い根拠と抜粋の連続一致を確認し、昭和六十一年政令第五十四号と同名の別の政令を区別した。
- [読替語の逆順10件と引用内外17件](reverse17.json)。選定指針等省令の定義、正式名・番号と7条1項本文を照合。二語は逆順でそれぞれ独立して現れる。商標法施行規則16条の17件は準用先の特許法施行規則と直前の同令を照合。22条の読替引用内の似た文字列から帰属を引き継がない。
- 613827の[平成13年法律101号の附則16条3項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010704101.htm#DA00080)はURL中のInternetとinternetの両方を再取得。各201,766バイト、SHA256 d9b335eee9caec7ab5db70eec45e08076eb97f139a8d159413ba25c947e3b800 が一致したので小文字に統一。後の改正と制定時を分離。
- [残件](https://github.com/consulojichannel/-jp-houritu/blob/e6e1043891641788c4c5d91817b27dbb90c19081/data/open17.bin)はgzip JSONでIDの数字部分をキーに区画・理由を記載。「方法と再開条件」は区画番号から1を引いた位置。通常206,990、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補573は内数。平成24年法律63号の63件で33件一致、30件は括弧内の数字幅に差。掲載抄を改正法の適用版とみなさない。検証不能認定0。

ルートで python research/sweep/seventeen.py、python research/sweep/webseventeen.py、python research/sweep/audit17.py、python research/sweep/check_partition.py sixteen seventeen、python research/sweep/reverse17.py 当時の一括ZIP、lean research/sweep/Seventeen.lean を実行。版・項号等8件、同名33件の反例を拒否。Lean 4.12.0終了0。収録条23,067、項号21,697、制定時の条816、第7次以降の制定時項号802キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
