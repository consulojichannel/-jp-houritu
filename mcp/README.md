# 法譜（ほうふ、HŌFU） MCP

条文をつなぎ、法の歴史を読み解く。

[追加調査の版別内訳](https://github.com/consulojichannel/-jp-houritu/blob/main/research/sweep/TWENTYSEVEN.md) ／ 「制定時のみ」は制定原文の条番号を確認した記録です。項号を照合できた例もあります。現行の先は未確定です。

[調査ワークスペース](https://consulojichannel.github.io/-jp-houritu/desk.html) ／ [未解決293,419行の全件照合](https://github.com/consulojichannel/-jp-houritu/tree/main/research/sweep) ／ [Vaultの使い方とZIP](https://github.com/consulojichannel/-jp-houritu/blob/main/VAULT.md)

MCPでは scope に「再照合」を指定。例は state「未確定」、query「定義照合」、detail の ID「JP261214-000535」。初版「未解決」の内数です。

公開 GitHub リポジトリ consulojichannel/-jp-houritu のデータを読むローカル stdio サーバー。Python 3.10 以上、標準ライブラリのみ。トークン、Pages、専用API、外部の実行サービスは不要。検索語はクライアントからローカルプロセスに届き、GitHubへの取得は必要な分割ファイル単位。LLMサービス側の入力の扱いは利用先設定を確認してください。

## 取得と準備

[サーバー単体を保存](https://raw.githubusercontent.com/consulojichannel/-jp-houritu/main/mcp/law_mcp.py)。端末で次を実行できます。macOS等では python を python3 に読み替えてください。

    curl -fL https://raw.githubusercontent.com/consulojichannel/-jp-houritu/main/mcp/law_mcp.py -o law_mcp.py
    python law_mcp.py --update --sync

初回にリポジトリID 1495865619 と所有者を確認して main のコミットを固定。通常起動も初回検索時に自動固定します。--sync は全データをまとめてキャッシュするため、空き容量と通信量に注意してください。全法令を対象にした本文・履歴検索は事前同期推奨。--update は最新コミットを選択、サーバーを再起動して反映。--commit に40桁のコミットを渡すとその版だけを使用。キャッシュはホームの .law-atlas-jp 以下で版別。--cache で別の保存先を指定できます。--offline では未取得分の取得を拒否します。更新と同期は端末からのみ指定できます。MCPツールは検索と詳細の2種類だけで、任意URL・任意コマンド・外部書込は受け付けません。

## 接続

例の絶対パスは保存した実ファイルに置き換え、各クライアントを再起動します。必要なら python も絶対パスにします。

[Claude Code 公式](https://code.claude.com/docs/en/mcp)

    claude mcp add --transport stdio law-atlas -- python /absolute/path/law_mcp.py
    claude mcp list

[Codex CLI 公式](https://developers.openai.com/codex/mcp/)

    codex mcp add law-atlas -- python /absolute/path/law_mcp.py
    codex mcp list

[Claude Desktop のローカル接続](https://modelcontextprotocol.io/docs/develop/connect-local-servers)

設定の開発者メニューから claude_desktop_config.json の既存 mcpServers に項目を追加します。Windowsでは絶対パスの区切りを二重にエスケープしてください。

    {"mcpServers":{"law-atlas":{"command":"python","args":["/absolute/path/law_mcp.py"]}}}

## 利用例

- search {"scope":"参照","law":"131AC0000000011","article":"93","target":"民法","target_article":"1057"}
- detail {"id":"JP261214-000674"}
- search {"scope":"調査","query":"改正前","state":"不存在候補","limit":5,"offset":0}
- search {"scope":"判例","law":"民法","article":"724"}
- search {"scope":"条文","query":"民法施行法第93条"}
- search {"scope":"履歴","law":"131AC0000000011","query":"公証人法"}
- search {"scope":"法令","query":"砂防法"}
- search {"scope":"候補","target":"厚生年金保険法"}

law と target はIDまたは法令名部分一致。厳密な識別にはIDを使います。article と target_article は数字または 12_2 形式。query は各対象での部分一致で、参照は名称・ID・状態、調査は抜粋や判定も含みます。履歴は配布済みの抜粋が対象。既定10件、最大30件。次のoffset が null で終了。条文は冒頭1,800文字、詳細履歴は直近の変化2回まで。全文と各時点は各出典へ。未確認は不存在を意味しません。参照先推定と判例の評価は Lean の証明外です。

[データ辞書と限界](../research/README.md) ／ [調査台帳](../research/INDEX.md) ／ [調査室](https://consulojichannel.github.io/-jp-houritu/research.html)

第27次を含む再照合。対象は初版未解決293,419行。「制定時のみ」7,506行は収録版の先IDが未確定。例は JP261214-002633。番号表の所属は適用時期の判断を含みません。
