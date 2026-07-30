from sqlalchemy import select
from sqlalchemy.orm import Session

from personal_ai_agent.models import HomeEvent
from personal_ai_agent.schemas import HomeEventCreate


class HomeEventRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, payload: HomeEventCreate) -> HomeEvent:
        event = HomeEvent(
            event=payload.event,
            source=payload.source,
            metadata_json=payload.metadata,
        )
        self.session.add(event)
        self.session.flush()
        self.session.refresh(event)
        return event

    def list_recent(self, limit: int = 100) -> list[HomeEvent]:
        statement = (
            select(HomeEvent)
            .order_by(HomeEvent.occurred_at.desc(), HomeEvent.id.desc())
            .limit(limit)
        )
        return list(self.session.scalars(statement))
