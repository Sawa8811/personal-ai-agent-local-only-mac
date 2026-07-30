# Personal AI Agent TODO

Personal AI Agent（Local Only）の実装進捗を管理するためのTODOリスト。

## 現在の進捗

- [x] ローカル実行前提のプロジェクト方針を整理する
- [x] FastAPI の基本アプリケーションを作成する
- [x] PostgreSQL / SQLAlchemy による Home Event 永続化を実装する
- [x] `POST /events/home` を実装する
- [x] `GET /events/home` を実装する
- [x] `GET /health` を実装する
- [x] Docker Compose で API / PostgreSQL を起動できるようにする
- [x] pytest / ruff による検証を通す
- [x] Git repository を初期化する
- [x] GitHub 公開リポジトリへ push する
- [x] Notion TODO データベースを作成する
- [x] Notion TODO データベースへ現在の進捗を同期する

## 次にやること

- [ ] Home Event type を正規化する
- [ ] Shortcut から `POST /events/home` を呼ぶ手順を文書化する
- [ ] Shortcut 実機連携テストを行う
- [ ] Notion Projection Adapter を追加する
- [ ] 完了したタスクを Notion 側で自動的にチェックする仕組みを作る
- [ ] Amazon 注文メールを取り込む Shopping Intake を設計する
- [ ] Gmail API 連携の認証方式を決める
- [ ] ChatGPT 会話を Knowledge Entry として保存する入口を作る
- [ ] Knowledge Entry から Task Candidate を抽出する
- [ ] Daily Summary job を作成する

## 運用メモ

Notion は表示用の Projection として扱う。真の進捗データは将来的に Database 側へ保持し、Notion には読みやすい形で同期する。

Notion TODO database:
https://app.notion.com/p/5d2fbb1e2a19465c8cc4b9c2c60defc2
