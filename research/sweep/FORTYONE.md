# 法譜　第41次の再検査

[第40次](FORTY.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分](../../data/fortyone.bin) ／ [残件と追補](https://github.com/consulojichannel/-jp-houritu/blob/b85ae5b181aa8f1f428fadf4bd35c8e6d032befa/data/open41.bin) ／ [反例検査](audit41.py)

2026-12-14固定887,430行のうち初回未解決293,419行を追跡。収録先116,564（存在116,535、削除7、不存在候補11、資料・範囲保留11）、制定時のみ8,770、未確定168,085。後二者の収録先IDは空。前次168,331から区画順に53、0、62、33、70、28、0の計246を分離。収録版143と制定時103を区別した。

## 原文の読み替えと改正指示の範囲

12月15日検査。第2区画の10件は旧版を対照して保留を維持した。[令和8年9月30日官報号外第215号219頁](https://www.kanpo.go.jp/20260930/20260930g00215/pdf/20260930g002150219.pdf)の右側は省令第144号第26条。上段が改正後、下段が改正前で、規程の第1・5・6条が並ぶ。左側の第27条は別の規則である。第5条の一～三は省略されており、各号の全文をこの表では確認できない。

- 054287の[第4条](https://laws.e-gov.go.jp/law/323M40000100056/20261001_508M60000100144#Mp-At_4)と054321など9件の[第13条](https://laws.e-gov.go.jp/law/323M40000100056/20261001_508M60000100144#Mp-At_13)は旧規程と収録版の本文が同じ。引用先の法律は[2024年4月1日版](https://laws.e-gov.go.jp/law/323AC0000000129/20240401_505AC0000000031)と[2026年6月5日版](https://laws.e-gov.go.jp/law/323AC0000000129/20260605_508AC0000000031)の指定部分が一致した。後者は再取得時の接続切断のため保存済みXMLを版とSHA-256で照合した。
- [令和7年法律第87号第29条](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/21920251212087.htm#CA01270)による旧16・18・19・21条の移動と、規程側の引用を書き換える指示を分けた。官報の正誤や個別の適用条件は未確定。番号を自動補正していない。

## 制定時の附則と同年の法律番号

第4区画の33件で起点の略称・定義・元版と衆議院の附則本文を突合し、平成25年法律第63号21件と平成24年法律第63号12件を分離した。元の抽出値を残して先附則を復元した。[平成25年の附則第21条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18320130626063.htm#DA00458)と[平成24年の附則第65条](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#DA01135)が例。第5区画の制定時70件とは別。追加調査した384件は元位置を照合し、列挙範囲・別原本の不足・題名の競合を追補した。別記373件は引き継ぎ。

残件はgzip JSON。十進ID別の区画と理由、区画番号−1の位置に方法と再開条件を記録。指定外は作業区分。通常167,712と別枠373（附則掲載148、名称内216、定義語8、構造保留011476）。検証不能認定0。

ルートで python research/sweep/fortyone.py、python research/sweep/webfortyone.py、python research/sweep/audit41.py、python research/sweep/check_partition.py forty fortyone、lean research/sweep/Fortyone.lean を実行。版・項号等8件の反例を拒否。Lean 4.12.0終了0。収録条30,467、項号31,905、制定時の条859、第7次以降の制定時項号927キーの配布表への所属を検査。抽出・解釈・適用時点・法的妥当性は証明対象外。全行の個別精読を意味しない。
