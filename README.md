# 法譜（ほうふ、HŌFU）

新規取得の一次資料は[e-Gov 法令API v2](https://laws.e-gov.go.jp/api/2/swagger-ui/)です。[公共データ利用規約第1.0版（PDL1.0）](https://www.digital.go.jp/resources/open_data/public_data_license_v1.0)に基づき加工しています。基準日2026年12月14日の現行9,003法令と未施行1,311版を別に管理します。附則は各版のXMLで出現順と改正法令番号を保持し、法令数には加えません。

公開台帳は旧一括XMLを加工した固定資料です。履歴51,596版はGit由来です。APIから直接取得した資料は各記録の出典で区別します。版・本文・参照位置の照合が完了するまで台帳の移行は保留します。 [出典と検証範囲](https://consulojichannel.github.io/-jp-houritu/sources.html)

条文をつなぎ、法の歴史を読み解く。

[3者の画面レビュー](UX-REVIEW.md) ／ [動きと配信](MOTION.md)

[第77次の集計・資料](https://github.com/consulojichannel/-jp-houritu/blob/main/research/sweep/SEVENTYSEVEN.md) ／ 「制定時のみ」は制定原文の条番号を確認した記録です。項号を照合できた例もあります。現行の先は未確定です。

[調査ワークスペース](https://consulojichannel.github.io/-jp-houritu/desk.html) ／ [未解決293,419行の全件照合](https://github.com/consulojichannel/-jp-houritu/tree/main/research/sweep)

MCPでは scope に「再照合」を指定。例は state「未確定」、query「定義照合」、detail の ID「JP261214-000535」。初版「未解決」の内数です。

日本の法令の引用をたどる非公式プロジェクト。2026年12月14日基準。

- [法律のバグを探せ！](https://consulojichannel.github.io/-jp-houritu/) ／ [全30問](https://consulojichannel.github.io/-jp-houritu/#play) ／ [事件簿](https://consulojichannel.github.io/-jp-houritu/research.html#files)
- [調査室・全件検索とCSV](https://consulojichannel.github.io/-jp-houritu/research.html)
- [4D探索](https://consulojichannel.github.io/-jp-houritu/#explore-93)
- [調査台帳とデータ辞書](research/README.md) ／ [個別台帳索引](research/INDEX.md)
- [Claude・Codex用のローカルMCP](mcp/README.md)

引用先の不一致は法律の誤りを意味しません。官報が正本です。法的助言ではありません。訂正には各記録から公開Issueを利用できます。個人情報や非公開資料を含めないでください。

[反証レビュー100件](research/review/README.md) ／ [歴史をたどる](https://consulojichannel.github.io/-jp-houritu/research.html#history) ／ [分野別集計](https://consulojichannel.github.io/-jp-houritu/research.html#analysis)

[Three.js 0.160.1](https://www.npmjs.com/package/three/v/0.160.1) の座標変換とSVGで参照を描画。[MIT](THREE-LICENSE.md)。[IBM Plex Sans ラテン文字版](https://www.npmjs.com/package/@fontsource-variable/ibm-plex-sans/v/5.2.7) は [SIL OFL 1.1](PLEX-LICENSE.md)。両方をサイト内配信し、外部CDNへの接続は不要です。
