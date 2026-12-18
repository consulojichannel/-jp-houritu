# 法譜　第4次の補足資料と統合結果

[12区画](FOURTH.md)の次に、IDを突合し追加分だけ計上。05履歴は制定時のみ4件、13追加は列挙3,001件、14追加は定義564件、15追加は準用62件。計3,631件は相互・直前台帳・193保留と重複なし。16追加の147件は既存IDに追跡資料を追加し0件加算。補足前の専門班成果は別加算しない。

2026-12-14 同版。初版887,430行の内数293,419行中、収録先35,130（存在35,101・削除7・不存在候補11・資料か範囲の保留11）、制定時のみ4,502、その他未確定253,787。制定時のみは現行の先IDなし。前条等は別枠。全件機械照合と個別の資料確認を区別する。

## 追跡資料

- [011476](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-011476) は[1946年10月29日官報5938号206頁](https://dl.ndl.go.jp/pid/2962451/1/6)の施行規則2条一イでも「法第二條第一號イ」。[同月19日5930号121頁](https://dl.ndl.go.jp/pid/2962443/1/7)の本法2条は定義、3条一イに戦時補償特別税。公布時点の記載を確認した範囲で、官報正誤・起草理由・適用条件は未確定。3条への補正や責任帰属はしない。
- [652161](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-652161) と652169。平成16年法104附則1条4号の13条4項に対して[平成17年法25第10条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/16220050401025.htm)で5項、[平成18年法20第9条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/16420060331020.htm)で6項。6掲載先中5件で対応。異なる掲載先の抄を合成せず、未解明の版差を残す。

[差分台帳](https://github.com/consulojichannel/-jp-houritu/blob/24588d0dfdf8ce1e03f8af100266e768763b8a7d/data/follow.bin)は gzip JSON 行番号辞書、附則追跡は追加根拠のみ。[保留理由](../../data/fourthhold.bin)は別表。再検査はルートで `python research/sweep/follow.py`、`python research/sweep/webfollow.py`、`lean research/sweep/Follow.lean`。Lean 4.12.0終了0。版と番号の異なるキーで条12,527、項号10,486、制定時424を確認。原文の機械抽出や参照先推定、適用条件、法的正否は証明外。
