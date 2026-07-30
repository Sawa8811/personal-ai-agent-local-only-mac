# Personal AI Agent（Local Only）

Mac mini 上でローカル実行する生活管理 AI Agent。Apple Home / Home Assistant は自動化、AI Agent は記録・分析・知識化・Todo 管理を担当する。

## 方針

- Apple Home / Home Assistant は Home デバイスの制御と Automation を担当する。
- macOS Shortcut は Event だけを FastAPI に送信する。
- AI Agent は Home を直接制御しない。
- PostgreSQL を真のデータストアとし、Notion は表示・整理用の Projection として扱う。
- 第一段階では Rule Based + Python で開始し、将来 Local LLM / OpenAI API を Adapter として追加する。

## 現在の実装範囲

- `POST /events/home`: Apple Home / Shortcut 由来の Home Event を登録する。
- `GET /events/home`: 登録済み Home Event を新しい順で取得する。
- `GET /health`: API の起動確認を行う。
- PostgreSQL + SQLAlchemy による永続化。
- Docker Compose による PostgreSQL / API 起動。

## 起動方法

```bash
cp .env.example .env
docker compose up --build
```

API:

```text
http://localhost:8000
```

## Shortcut から送る Payload 例

```json
{
  "event": "sleep",
  "source": "apple_home_shortcut",
  "metadata": {
    "room": "bedroom"
  }
}
```

最小形は次のとおり。

```json
{
  "event": "sleep"
}
```

## ローカル開発

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
docker compose up -d postgres
TEST_DATABASE_URL=postgresql+psycopg://agent:agent@localhost:55432/personal_ai_agent .venv/bin/python -m pytest
.venv/bin/ruff check .
```

## 次の実装候補

- Home Event の event type 正規化。
- Notion Projection Adapter。
- Amazon 注文メールの Shopping Intake。
- Knowledge Entry / Task Candidate の抽出。
- Daily Summary job。
