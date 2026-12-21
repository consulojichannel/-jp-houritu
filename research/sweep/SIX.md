# 法譜　第6次の再照合

[前段](WAVE5.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html?sweep=1) ／ [累積差分 gzip JSON](https://github.com/consulojichannel/-jp-houritu/blob/008a5f5f8341f3a962fb17cb1789c74fea5e4bf1/data/six.bin) ／ [版別索引](https://github.com/consulojichannel/-jp-houritu/blob/008a5f5f8341f3a962fb17cb1789c74fea5e4bf1/data/sixheads.bin)

2026-12-14の固定した887,430行中、初版未解決293,419行を追跡。収録先52,656（存在52,627、削除7、不存在候補11、資料・範囲保留11）。制定時のみ4,602は先IDを空欄に維持。未確定236,161。収録先IDなし計240,763。

第5次未確定245,947行のうち、7区画の最終差分は順に3,352、717、2,095、1,368、1,002、1,093、159。調査対象には専門区画との重なり970行があるが、採用IDの重複は0。原文位置と版を再照合し、収録版9,735、制定時のみ51（5区画47、6区画4）を分離。第7区画は定義語保留178行から159行を再確認。例は[列挙](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-012789)、[読替](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-013836)、[定義範囲](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-013504)、[制定時のみ](https://consulojichannel.github.io/-jp-houritu/research.html#JP261214-220812)。

sweepindex.bin に対して six.bin をIDで優先し、結果が未確定のものを抽出。通常234,890、改正附則掲載のみ1,035、名称内216、定義語保留19、構造保留1。初回理由の上位は表・列挙54,127、引用・読替41,968、自他競合34,511、切替33,661、旧法時点28,438。保留や題名中の番号を解決に含めない。

ルートで `python research/sweep/six.py`、`python research/sweep/websix.py`、`lean research/sweep/Six.lean`。Lean 4.12.0終了0。版別の条17,473、項号16,030、制定時428キーについて配布表への所属を検査。機械照合であり、全行の個別精読、参照先の解釈、適用時点、法的効果の立証は含まない。
