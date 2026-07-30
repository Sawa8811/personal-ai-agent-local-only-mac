# ローカルファーストの生活管理 Agent として構築する

Personal AI Agent は Mac mini 上で Docker 化して常駐させ、初期データストアから PostgreSQL を利用する。生活ログ、購入履歴、知識、Todo は個人データとして長期蓄積されるため、クラウドサービスは表示・通知・補助連携に限定し、Database を真のデータとして保持する。

**Status**: accepted

**Considered Options**

- Notion を主データにする: 初期実装は速いが、将来の分析、移行、障害時復旧が Notion の制約に引っ張られる。
- SQLite から開始する: 初期実装は軽いが、集計、全文検索、将来の Dashboard、長期運用を考えると早期に移行作業が発生する。

**Consequences**

PostgreSQL を Docker Compose で同梱し、Repository 層を SQLAlchemy で実装する。将来クラウド DB や別ホスト DB に移す場合も、接続 URL を差し替え、FastAPI の外部 Interface は維持する。
