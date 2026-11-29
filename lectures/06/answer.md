# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

### 取り組んだレベル

発展（Codex）

### やったこと

2026年11月29日に Codex の公式ドキュメントを読み、第6回の演習で使う `app/mcp_servers.json` と比べた。演習のファイルでは、`mcpServers` の下に `glossary` があり、`uv run python -m app.mcp_server` で用語集サーバーを起動する設定になっていた。

### 結果

| 比べた項目 | 演習のエージェント | Codex |
| --- | --- | --- |
| 設定を書く場所 | 講座リポジトリの `app/mcp_servers.json`。JSON の `mcpServers` にサーバー名を書く。 | `~/.codex/config.toml` またはプロジェクトの `.codex/config.toml`。TOML の `[mcp_servers.glossary]` に書く。 |
| コマンドで起動（stdio） | `glossary` の `command` が `uv`、`args` が `run`, `python`, `-m`, `app.mcp_server`。 | 同じ `command` と `args` を TOML に書く。どちらもクライアントがサーバーを起動し、標準入出力でやり取りする。 |
| URL で接続（Streamable HTTP） | `glossary` に `"url": "http://127.0.0.1:8000/mcp"` を設定する。 | `[mcp_servers.glossary]` に `url = "http://127.0.0.1:8000/mcp"` を書く。どちらも、クライアントから到達できる場所で起動済みのサーバーに接続する。 |
| 有効になる範囲 | 講座のエージェントが読み込む、そのリポジトリの設定。 | ユーザー設定は複数のプロジェクトで使える。プロジェクト設定はそのプロジェクトで使え、Codex で信頼済みにした場合に読み込まれる。 |

演習の用語集サーバーを Codex から標準入出力で使う場合は、次のように書ける。起動時の作業ディレクトリは、`app.mcp_server` を実行できる講座リポジトリのルートを想定している。

```toml
[mcp_servers.glossary]
command = "uv"
args = ["run", "python", "-m", "app.mcp_server"]
```

URL 接続に切り替える場合は、先に `uv run python -m app.mcp_server --http` でサーバーを起動し、次の設定を使う。

```toml
[mcp_servers.glossary]
url = "http://127.0.0.1:8000/mcp"
```

### 気づき・疑問

設定ファイルの形式や置き場所はクライアントによって違うが、同じ MCP サーバーを使うための `command`・`args` や `url` は共通していた。用語集サーバーをこの講座でだけ使うなら、Codex のプロジェクト設定に置くと適用範囲が分かりやすいと感じた。今後は、同じサーバーに接続したとき、ツール名や説明がクライアントごとにどう表示されるかも比べてみたい。

### 参照した公式ドキュメント

- [OpenAI — Model Context Protocol（Codex CLI）](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
- [OpenAI — Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)
