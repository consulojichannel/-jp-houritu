[第363次までの最新集計・検証手順](ROUND363.md)

新規取得の一次資料は[e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)です。[公共データ利用規約第1.0版（PDL1.0）](https://www.digital.go.jp/resources/open_data/public_data_license_v1.0)に基づき加工しています。基準日2026年12月14日の現行9,003法令と未施行1,311版を別に管理します。附則は各版のXMLで出現順と改正法令番号を保持し、法令数には加えません。

公開台帳は旧一括XMLを加工した固定資料です。履歴51,596版はGit由来です。APIから直接取得した資料は各記録の出典で区別します。版・本文・参照位置の照合が完了するまで台帳の移行は保留します。 [出典と検証範囲](https://consulojichannel.github.io/-jp-houritu/sources.html)

# 未解決293,419行の再照合

[第358次の訂正履歴](ROUND358.md)では、第347次で公開した1件（地方環境局組織規則第13条→第14条第6号）を、用語が引用先の条に無く第15条第6号にある条ズレと確認して撤回し、未確定へ戻した。あわせて公開済みの2件を確認し、公開を維持した。該当IDと一次XMLの根拠は[訂正台帳](erratum358.json)にある。

[第355次の訂正履歴](ROUND355.md)では、第354次で加えた検査を公開済みの全行に当て直し、誤りと確認した26件を撤回して未確定へ戻した。該当IDと一次XMLの根拠は[訂正台帳](erratum355.json)にある。

[第353次の訂正履歴](ROUND353.md)では、公開済みの29件を撤回し、未確定へ戻した。該当IDと一次XMLの根拠は[訂正台帳](erratum353.json)にある。

[第351次の訂正履歴](ROUND351.md)では、公開済みの16件の参照先を撤回し、未確定へ戻した。該当IDと一次XMLの根拠は[訂正台帳](erratum351.json)にある。

[第42次の訂正履歴](FORTYTWO.md)では第31次の8件の先を社債、株式等の振替に関する法律第148条第1項に訂正した。既存の結果を引用する場合は版と[差分](corrections42.json)を確認してください。

[事件記録を検索](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [原文例52件](examples.md) ／ [集計・初版との対応表](counts.json) ／ [凍結した前回台帳](https://github.com/consulojichannel/-jp-houritu/tree/e7d80b885f72bf18021a925d25d29aeb5f5c53cf/research)

2026年12月14日基準。同日に調査。公式e-Gov法令検索の一括XMLを再抽出し、9,003法令の全887,430行について法令、条番号、引用位置から作った抜粋と初版の行IDを照合した。初版で未解決の5,582法令293,419行だけを別台帳として追跡。前条等の相対参照、従来の候補・削除・保留は混ぜていない。初版は比較のため維持。再照合による行の増減、欠落、重複は各0。

|結果|行数|読み方|
|---|---:|---|
|存在|5,222|採用版の通常番号表に一致|
|削除|7|削除表に一致|
|不存在候補|11|どちらにも同番号なし|
|附則資料不足|8|抄録等のため保留|
|範囲要確認|3|範囲表記の精査が必要|
|未確定|288,168|法令名や適用時点を補う根拠が不足|

**全行は機械照合。個別の法的精査を完了した件数ではない。** 52件で対象付近の原文を抜き取り確認し、うち19件に[個別の公的資料メモ](notes.json)を追加。法令本文上の参照先を置けた5,251行は定義照合2,560、同文直前明示1,996、名称番号一致497、正式名192、明示範囲終点6。文脈により20,616行の暫定対応を保留に戻した。最終未確定と番号表保留の計288,179行にLean判定はない。

## 何を確かめたか

1. e-Gov一括XMLの本則をSentence順に接続し、前後の文字、項、改行位置、表セル、引用符、括弧、読替・準用・改正時点の語、同じ法令の定義と範囲を機械照合。現行の正式名・法令番号と一意に対応する定義を優先した。引用内の自法名、置換表の略称、括弧内から外への「同法」等は保留。明示名も引用文中の字面を表し、読替後の適用を保証しない。旧法の表記や範囲、異体字に見逃しがあり得る。
2. 未確定行では自法と同条の前後300文字以内の既存参照先（直前・直後各最大1件）、保留前の暫定先についても同番号を比較。前後の候補は同番号が存在しても選定しない。比較のみの配列は参照行ID、法令ID、観測値。ID 0は保留前、行自身は自法。比較不能、範囲や抄録も「確認できず」に含む。表列はXML内の順序で結合セル展開前。
3. 全行で参照元の[houritsu](https://github.com/Kohei-Wada/houritsu)収録差分抜粋と、同じ行内の当該表記前後各最大8文字込みで16文字以上の一致を検索。63,779行に一致。主に2015年以降の抜粋で、初回観測も含む。別条での同文を含み得るため成立日・旧版の適用根拠にはしない。
4. 保存済みの[衆議院制定法律137本](docs.json)で法令別に対象16,190行を検索。段落の条参照と前後各8文字が一致した2,585行を記録。残る277,229行はこの照合の対象資料なし。原文リンクは最初の同文の近傍、アンカーがなければ資料冒頭。資料未収録や不一致は不存在を示さない。
5. [Lean 4.12.0](Sweep.lean)の native_decide で5,240行、重複を除く2,220組の法令ID・本則/附則・番号を検査。終了コード0。抽出、表の完全性、略称・先行詞の認定、歴史的な適用時期は証明外。候補11件のうち7件は過去の改正本文で同番号を確認した。例は[旧商法293条ノ3](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/00719500510167.htm#CA00357)。残り4件は関税法29条ノ8、漁業法59条の2、政治資金規正法35条、健康保険法43条ノ8の当時資料が未確認。官報が正本。非公式で、法律上の誤りや責任の断定、法的助言を目的としない。

## 台帳と再現

リポジトリ直下でPython 3.11以上。公開済み台帳の照合は標準ライブラリのみ。IDを渡すと一次資料の版別URLを組み立てる。基準版と法令名は data/catalog.bin の laws に法令IDで結合する。全てのbinはUTF-8 JSONのgzip。data/sweepindex.bin は行IDから先の法令添字（未定は−1）、結果、附則フラグ、規則への対応表。data/sweepN.bin のNはIDの数値部を10,000で割った整数部。キーは数値部の先頭ゼロを除いた文字列。位置は条本文の0始まりの文字位置。沿革一致は日付とcommit、制定一致は抜粋とアンカー。data/sweepnotes.bin は個別資料。初版の扱いは[データ辞書](../README.md)を参照。

```
python research/sweep/verify.py
python research/sweep/verify.py JP261214-000535
lean research/sweep/Sweep.lean
```

再生成は作業コピーで実行する。lxml と当時の [e-Gov一括XML](https://laws.e-gov.go.jp/) が別途必要。原本ZIPのSHA-256は ce1307f4784bedbf25f5ebda2598202e5d5de5b0ebc555339e9ac31d9d2726ee。別日のZIPでは停止する。制定資料の照合結果は保存済みdocs.jsonを入力とし、自動で外部への再取得はしない。最初の2処理は同じ版・コードなら同一DB指定で法令単位から再開可能。コードや版を変える場合は新しいDBを指定。DBや原本ZIPは公開不要。

```
python -m pip install lxml
python research/sweep/extract.py laws.zip cache.db
python research/sweep/resolve_extra.py cache.db
python research/sweep/publish.py cache.db
python research/sweep/verify.py
lean research/sweep/Sweep.lean
```


## 別枠11件の追補

附則8件は採用版が抄録。過去の本文・改正指示・改正前への言及を確認した。範囲3件のうち地方税法は削除範囲内、租税特別措置法2件は対象の範囲外だった。初回機械判定は変更せず、追補はLean対象外。

- [JP261214-447604](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-447604)　地方税法の採用XMLに699条〜700条の50を削除と記載。700条の4はその範囲内。単独の削除見出しではない。 [該当箇所](https://laws.e-gov.go.jp/law/325AC0000000226/20261124_508AC0000000002#Mp-Ch_4-Se_1:2-At_699:700_50)

- [JP261214-505737](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-505737)　2002年法律79号3条に租税特別措置法68条の78本文。採用版の3つの枝番範囲（42条の7〜8、57条〜57条の3、67条の9〜11）のいずれにも入らず、採用版では単独番号なし。初回の範囲保留は法令単位のため過大。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15420020703079.htm#CA01704)

- [JP261214-509068](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-509068)　2002年法律79号3条に租税特別措置法68条の74本文。採用版の3つの枝番範囲（42条の7〜8、57条〜57条の3、67条の9〜11）のいずれにも入らず、採用版では単独番号なし。初回の範囲保留は法令単位のため過大。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15420020703079.htm#CA01672)

- [JP261214-622073](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-622073)　2001年の確定給付企業年金法制定時の附則28条で被共済者の持分に関する経過規定を確認。本則28条と区別。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010615050.htm#DA00766)

- [JP261214-622077](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-622077)　2001年の確定給付企業年金法制定時の附則28条で被共済者の持分に関する経過規定を確認。本則28条と区別。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010615050.htm#DA00766)

- [JP261214-622082](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-622082)　2001年の確定給付企業年金法制定時の附則28条で被共済者の持分に関する経過規定を確認。本則28条と区別。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/15120010615050.htm#DA00766)

- [JP261214-810983](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-810983)　2012年法律62号10条に国共済法附則12条の3第3号の改正指示。現行の抄録には見出し未収録。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822062.htm#CA00174)

- [JP261214-811034](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-811034)　2000年法律21号1条に国共済法附則12条の2の2の本文。現行の抄録からは確定不可。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/h147021.htm#CA00039)

- [JP261214-811044](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-811044)　2012年法律62号10条に国共済法附則12条の3第3号の改正指示。現行の抄録には見出し未収録。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822062.htm#CA00174)

- [JP261214-811047](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-811047)　2000年法律21号1条に国共済法附則12条の3の2の本文。現行の抄録からは確定不可。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/h147021.htm#CA00048)

- [JP261214-811049](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-811049)　2012年法律63号の附則に改正前国共済法附則12条の8を明示。旧版への言及で、現行の効力は未確認。 [該当箇所](https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/housei/18020120822063.htm#DA00903)
