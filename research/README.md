# 法譜（ほうふ、HŌFU） 調査台帳 v1

条文をつなぎ、法の歴史を読み解く。

[追加調査の版別内訳](https://github.com/consulojichannel/-jp-houritu/blob/main/research/sweep/FOLLOW.md) ／ 「制定時のみ」は当時の見出しだけを確認した記録です。現行の先は未確定です。

[調査ワークスペース](https://consulojichannel.github.io/-jp-houritu/desk.html) ／ [未解決293,419行の全件照合](https://github.com/consulojichannel/-jp-houritu/tree/main/research/sweep) ／ [Vaultの使い方とZIP](https://github.com/consulojichannel/-jp-houritu/blob/main/VAULT.md)

MCPでは scope に「再照合」を指定。例は state「未確定」、query「定義照合」、detail の ID「JP261214-000535」。初版「未解決」の内数です。

[番号別索引](INDEX.md) ／ [検索・CSV](https://consulojichannel.github.io/-jp-houritu/research.html) ／ [例・年金の読替表](records/79/JP261214-792280.md) ／ [裁判例](cases.json)

調査日と基準日は2026年12月14日。官報が正本。非公式で法的助言を目的としない。見つからない引用は法律の誤りを意味しない。

[追跡調査433件と訂正6件](followup/README.md) ／ 以下の件数と未調査表示は初版時点。

## 範囲と残件

[e-Gov 法令検索](https://laws.e-gov.go.jp/)の一括XMLを加工。ZIPの SHA-256 は ce1307f4784bedbf25f5ebda2598202e5d5de5b0ebc555339e9ac31d9d2726ee。未施行行を除いた9,003法令、うち本則の条がある7,802法令。本則中の第…条の抽出行887,430件が母数。日本語で可能なあらゆる引用表現の総数とは異なる。存在591,059、未解決293,419、不存在候補2,102、削除643、附則資料不足164、範囲要確認39、対象外4。

後五区分2,952件の原文照合と参照元の履歴比較、関連する766法令の法令番号・制定文欄・採用版の施行と改正名を機械調査。参照先の本則2,769件で見出しを比較。附則183件の旧版比較は未実施。削除を含む範囲表示は単独見出しと異なる。見出し未検出は不存在の新たな証明ではない。旧版にあった見出しを後の収録版で検出できない例は298件。照合の区分は基準日版のまま。法的適用や引用意図は保留。

[日本法令索引](https://hourei.ndl.go.jp/simple) は詳細ページから同一法令IDへのリンクがある119件を採用。取得制限により一部未取得。[衆議院の制定法律一覧](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/menu.htm)第1〜222回の公布年・法律番号を照合。第142〜222回は同回の成立議案の件名も照合。議案区分は閣法が内閣、衆法・参法は各院の議員提出区分。法律以外に同じ分類は当てはめない。これらの資料が得られたのは766法令中336、残り430は追加資料未確認。2,952件中両側2,006、片側だけ689、両側とも未確認257。法案単位の情報で、全会議の個別発言、全改正の起案者や理由、旧法・経過措置の法的適用は網羅していない。議事日程リンクは日本法令索引が示す会議の一例。政省令は制定文を確認し、原案執筆者は推定しない。

[裁判所](https://www.courts.go.jp/) の公開全文で旧民法900条・724条の最高裁2件を確認し該当判断を要約。個人情報・判決本文を転載しない。他の条文は個別判例未調査。未掲載は裁判例の不存在を意味しない。民法施行法の史料は[パズル](https://consulojichannel.github.io/-jp-houritu/)の年表にも掲載。

[houritsu](https://github.com/Kohei-Wada/houritsu/tree/9f579553368b1d22533ddf4d2be191d91d4b6ec6) の原データを加工。Enforced と amendment.enforced を照合。主に2015年頃以降で、初版観測や blame は文言の成立日を示さない。条番号を漢数字から正規化し本則のMarkdown見出しから次の見出しまでを版間比較、整数の削除範囲も展開。公布、施行、会議日を区別する。差分には見出しの形式変更も含む。転載時は出典・加工を明記し[利用条件](../sources.html)を確認。

## データ辞書と再検証

公開ファイルだけで検証できる。リポジトリを取得しルートで python research/verify.py を実行。全分割と索引の対応、7区分の総数、台帳全行の引用と原文、Leanソースのハッシュを確認。lean research/Check.lean と lean research/Reviewed.lean で番号表の証明を再実行できる。後者は native_decide でネイティブ実行系を信頼する。抽出、参照先推定、時点の選択、意味や判例の評価は証明の対象外。公開済みデータの照合用で、過去の原ZIPの再配布や抽出環境全体の複製は含まない。

- data/*.bin は gzip 圧縮 UTF-8 JSON。register.bin の rows の添字+1が行番号。JP261214- に6桁の番号を付けたIDはこの凍結版内で固定。将来の別基準日に番号を流用しない。各行は keys の参照元位置、元条、先位置（−1は不明）、先条、states のキー順の位置、附則なら1。枝は下線区切り。
- catalog.bin の laws の g が分割番号。e番号.bin は法令ID別に行番号、元条、先ID、先条、引用、状態、区分、規則、根拠、個別証明フラグ。b番号.bin は条本文、S接頭辞は基本附則。anchors番号.bin は本則のXML階層から組み立てた候補アンカーと元番号。表示側の仕様や欠番により着地に失敗する場合は版内で検索。
- h番号.bin は日付、コミット、本文抜粋、差分抜粋、関連先。calendar.bin は公布・施行情報。findings.bin の notes は番号別に元と先の版URL、引用、判定、根拠、台帳パス、before（参照元履歴）、after（先履歴）。各履歴は施行日、コミット、版ID、改正名、検出状態、抜粋。sources.json、enact.json、cases.json、questions.json、coverage.json はそれぞれ立法資料、法令情報、裁判例、出題、網羅数。
- 2,952件に出題・判例関係の存在例45件を加えてMarkdown計2,997件。残る存在・未解決は機械抽出段階で個別立法調査未実施。引用はGitHubで表示中に y キーでコミット固定。訂正依頼は各記録のIssueリンクから。公開されるため個人情報の記入は避ける。

## 変更履歴

2026-12-14　調査台帳初版。以前のサイトに存在したデータも、個別台帳としての履歴はこの版から始まる。
