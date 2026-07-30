# Home 自動化と AI 分析の責務を分離する

Apple Home / Home Assistant / Shortcut は Automation Layer とし、AI Agent は Home デバイスを直接制御しない。Shortcut から送られる Payload は `{"event":"sleep"}` のような事実だけに絞り、睡眠不足や帰宅遅延などの判断は AI Agent 側で Database の履歴を見て行う。

**Status**: accepted

**Consequences**

Shortcut には業務ロジックを置かない。AI Agent の API は Command ではなく Event intake として設計し、将来 Home 制御を追加したくなった場合も別 ADR で明示的に再判断する。
