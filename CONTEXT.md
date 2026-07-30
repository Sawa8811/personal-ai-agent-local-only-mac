# Personal AI Agent

Mac mini 上でローカル実行する生活管理 AI Agent のドメイン用語集。Apple Home / Home Assistant は自動化を担当し、AI Agent はイベント収集、記録、分析、知識化、Todo 管理を担当する。

## Core

**AI Agent**:
生活イベント、購入情報、会話メモ、Todo を収集・整理・分析するローカル常駐システム。Home デバイスの直接制御は行わない。
_Avoid_: Home controller, automation engine

**Automation Layer**:
Apple Home、Home Assistant、macOS Shortcut で構成される自動化実行側の領域。AI Agent へ事実としての Event を送信する。
_Avoid_: AI automation, agent control

**Event**:
外部システムまたはユーザー操作から届く、時刻付きの事実。例: `sleep`、`arrive_home`、`light_on`。
_Avoid_: Command, action request

**Record**:
Database に永続化された正規データ。Notion の表示内容よりも Record を真のデータとして扱う。
_Avoid_: Notion page as source of truth

**Insight**:
蓄積された Record から導出される観察または提案。例: 帰宅時間の遅延傾向、睡眠不足、支出増加。
_Avoid_: Automation rule

## Integrations

**Notion Projection**:
Database の内容を Notion で見やすく表示するための同期結果。Notion 側を主データとして扱わない。
_Avoid_: Notion master data

**Shopping Intake**:
Amazon 等の注文メールから購入情報を取り込み、商品名、価格、注文日、到着日、分類を Record 化する流れ。
_Avoid_: Manual purchase memo

**Knowledge Entry**:
ChatGPT 会話や学習内容から生成される、摘要、タグ、キーワード、コードブロック、Todo 候補を含む知識単位。
_Avoid_: Raw chat log

**Task Candidate**:
会話やメモから AI Agent が Todo 化できる可能性があると判定した内容。Notion Task 化前に優先度や期限を補完できる。
_Avoid_: Every sentence as task
