# 法譜　第36次の再検査

[第35次](THIRTYFIVE.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/thirtysix.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/9d795a1fa5568af12c0fededf0b7fac4290d73f2/data/open36.bin) ／ [反例検査](audit36.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先112,058（存在112,029、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,283、未確定173,078。後二者の収録先IDは空。前次173,980から区画順に211、404、41、86、31、129、0の計902を分離。収録版894と制定時8を区別した。

## 数詞と参照範囲の境界

2026年12月15日再検査。第6区画を127行から129行へ更新した際に旧署名を拒否。追加2件も含めて再生成した。

- 391844・707160 の「第一号の一級地」は枝番号の1の1と読まない。[給与法第11条の3第2項](https://laws.e-gov.go.jp/law/325AC1000000095/20261118_508AC0000000079#Mp-At_11_3-Pr_2)の号は1〜5で、1号に一級地・百分の二十がある。407416 の「第三号の百億円」は[3号](https://laws.e-gov.go.jp/law/322AC0000000054/20260521_505AC0000000063#Mp-At_15_2-Pr_3)、553185 の「第五号の十一」は[枝番号5_11](https://laws.e-gov.go.jp/law/410M50000800066/20261020_508M60000800080#Mp-At_2)。後二者は既報の対照例。
- 614985は[平成14年政令292号第8条](https://laws.e-gov.go.jp/law/414CO0000000292/20021101_000000000000000#Mp-At_8)の位置1001で自令第1条第2項。「施行日前区分掛金納付月数」「平成十年換算月数」「第五条」は同項に3、1、1回。[同題の平成11年政令105号第1条第2項](https://laws.e-gov.go.jp/law/411CO0000000105/19990401_000000000000000#Mp-At_1-Pr_2)では全て0回。後続の614986・614987は引用の外の正式名が残るのでこの結論を継承しない。
- 表等の404行では元XMLのセルを復元。下欄356（うち結合で列がずれた13）、中欄20、二列の左欄9、表外19。欄の位置のみでは採用しない。

## 改正法の原本

第5区画は訂正後 SHA-256 `33ef59cd18503186d1890053552cfe66f6ecdb5c01f921ce0744ed926172da76` の差分を確認。制定時8件は[平成24年法律63号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#DA01135)の3件と[平成25年法律63号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#CA00003)の5件。列挙3件では抽出時の附則値0も保存し、起点から先附則を復元した。570672の[附則38条2項](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00563)は直後の表と区別。570674は[附則40条4項2号](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00597)。条・項・号の座標のみを確認し、収録先IDは空。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常172,705と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/thirtysix.py、python research/sweep/webthirtysix.py、python research/sweep/audit36.py、python research/sweep/check_partition.py thirtyfive thirtysix、lean research/sweep/Thirtysix.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条29,787、項号30,812、制定時の条850、第7次以降の制定時項号886キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
