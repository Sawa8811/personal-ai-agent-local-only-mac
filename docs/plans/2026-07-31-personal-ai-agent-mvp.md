# Personal AI Agent MVP Implementation Plan

> **For Claude:** Use `${SUPERPOWERS_SKILLS_ROOT}/skills/collaboration/executing-plans/SKILL.md` to implement this plan task-by-task.

**Goal:** Mac mini 上でローカル実行する Personal AI Agent の第一段階として、Apple Home / Shortcut 由来の Home Event を PostgreSQL に保存できる FastAPI API を構築する。

**Architecture:** FastAPI を外部 Interface、SQLAlchemy Repository を永続化 Interface として扱う。PostgreSQL を真のデータストアとし、Notion、Gmail、LLM は後続 Adapter として追加する。

**Tech Stack:** Python 3.13、FastAPI、SQLAlchemy、psycopg、PostgreSQL、Docker Compose、pytest、ruff。

---

### Task 1: Home Event API

**Files:**
- Create: `tests/test_home_events.py`
- Create: `src/personal_ai_agent/app.py`
- Create: `src/personal_ai_agent/schemas.py`

**Step 1: Write the failing test**

`POST /events/home` が `event`、`source`、`metadata` を受け取り、201 で保存済みデータを返すことをテストする。

**Step 2: Run test to verify it fails**

Run: `TEST_DATABASE_URL=postgresql+psycopg://agent:agent@localhost:55432/personal_ai_agent .venv/bin/python -m pytest tests/test_home_events.py -q`

Expected: `personal_ai_agent.app` が未実装のため失敗する。

**Step 3: Write minimal implementation**

FastAPI app factory、Pydantic schema、`POST /events/home`、`GET /events/home` を実装する。

**Step 4: Run test to verify it passes**

Run: `TEST_DATABASE_URL=postgresql+psycopg://agent:agent@localhost:55432/personal_ai_agent .venv/bin/python -m pytest tests/test_home_events.py -q`

Expected: `2 passed`

### Task 2: PostgreSQL Persistence

**Files:**
- Create: `src/personal_ai_agent/database.py`
- Create: `src/personal_ai_agent/models.py`
- Create: `src/personal_ai_agent/repositories.py`
- Create: `compose.yaml`

**Step 1: Write the failing test**

Home Event 登録後、一覧取得で同じ内容が返ることを確認する。

**Step 2: Run test to verify it fails**

PostgreSQL 接続または table 未作成で失敗することを確認する。

**Step 3: Write minimal implementation**

SQLAlchemy model、Repository、database initialization、Docker Compose の PostgreSQL を実装する。

**Step 4: Run test to verify it passes**

Run: `docker compose up -d postgres`

Run: `TEST_DATABASE_URL=postgresql+psycopg://agent:agent@localhost:55432/personal_ai_agent .venv/bin/python -m pytest`

Expected: 全テストが成功する。

### Task 3: Documentation

**Files:**
- Create: `CONTEXT.md`
- Create: `docs/adr/0001-local-first-agent.md`
- Create: `docs/adr/0002-home-automation-boundary.md`
- Create: `README.md`

**Step 1: Document domain language**

AI Agent、Automation Layer、Event、Record、Insight、Notion Projection を定義する。

**Step 2: Document hard-to-reverse decisions**

PostgreSQL first、Home 自動化と AI 分析の責務分離を ADR として残す。

**Step 3: Verify commands**

Run: `.venv/bin/ruff check .`

Run: `TEST_DATABASE_URL=postgresql+psycopg://agent:agent@localhost:55432/personal_ai_agent .venv/bin/python -m pytest`
