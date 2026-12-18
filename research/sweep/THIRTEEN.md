# 法譜　第13次の再検査

[第12次](TWELVE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](https://github.com/consulojichannel/-jp-houritu/blob/76d4e7d42687975ddd09d100c81439a18b0aafb8/data/thirteen.bin) ／ [残件・追補](https://github.com/consulojichannel/-jp-houritu/blob/76d4e7d42687975ddd09d100c81439a18b0aafb8/data/open13.bin) ／ [制定資料](acts13.json) ／ [反例検査](audit13.py)

2026-12-14固定887,430行中、初回未解決293,419行の内訳は収録先74,068（存在74,039、削除7、不存在候補11、資料・範囲保留11）、制定時のみ6,391、未確定212,960。後二者の219,351行に収録先IDはない。第12次214,738行から区画順に1,189、286、31、92、58、122、0を追加。合計1,778のうち収録1,709、制定時69（衆議院10資料22箇所）。

## 同じ年月日・同じ号でも版が違う

[令和3年法律11号](tax-chain21.json)の10件は制定時の指定箇所を確認。個人と法人を区別し[5版の旧条](tax-versions21.json)を対照。表第四号に限定される6件はさらに[同日別版](tax-sameday21.json)を取得。租税特別措置法12条3項と45条2項で、見出しを除いた第四号は2021年4月1日付の令2法8版が山村、令3法11版で削除、令3法19版では奄美。日付と号だけで結合できない。先の未取得という記述は追加取得前の記録。個別適用は未確定。

## 記録を残して保留した例

- [652387](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-652387)は同日掲載の附則抄と指定号が一致。[180828](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-180828)は「旧」の有無と「第二十三条第一号／第二十三条第一項第一号」の異文が残る。別記373件のうち37件に後続改正または限定定義の記録を追加。掲載先を改正法と同一視しない。
- [平成7年法律101号](food101.json)の509802と152608は後補。平成13年法律101号は別法。[恩給関連4件](pension-branch14-2.json)も後補を別記。819198は[官報号外224号301頁の転載](https://chikousai-tokyo.jp/chkstwp/wp-content/uploads/2016/04/15-05.pdf#page=82)の平成27年政令346号2条の末尾を82条と確認。46条3項の旧文は保留。

open13.bin は gzip JSON。未確定キーはJP261214-を除く十進番号。区画番号と理由、方法と再開条件の区画番号−1、初回同IDを参照。通常212,587、別記373（附則掲載先148、名称内216、定義語8、構造保留011476）。追補504 IDは残件の内数。検証不能認定0。

ルートで python research/sweep/thirteen.py、python research/sweep/webthirteen.py、python research/sweep/audit13.py、lean research/sweep/Thirteen.lean。税法の追加照合は上の各JSONのURLにある公的資料を版ID.jsonとして保存し、改正法HTMLは順にtax2021.htmとkaso19.htmとして同じフォルダに保存。python research/sweep/tax_versions.py フォルダ と python research/sweep/sameday.py フォルダ を実行。取得当時と異なるデータはハッシュ検査で停止する。

Lean 4.12.0終了0。収録条22,376、項号20,875、制定時の条726、第7次以降の制定時項号648キーの配布表への所属を確認。抽出、解釈、適用時点や法的妥当性は証明対象外。全行の個別精読を意味しない。
