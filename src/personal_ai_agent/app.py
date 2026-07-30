from collections.abc import Generator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, status
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from personal_ai_agent.config import Settings, get_settings
from personal_ai_agent.database import (
    create_database_engine,
    create_session_factory,
    init_database,
    session_scope,
)
from personal_ai_agent.models import HomeEvent
from personal_ai_agent.repositories import HomeEventRepository
from personal_ai_agent.schemas import HealthRead, HomeEventCreate, HomeEventList, HomeEventRead


def serialize_home_event(event: HomeEvent) -> HomeEventRead:
    return HomeEventRead(
        id=event.id,
        event=event.event,
        source=event.source,
        metadata=event.metadata_json,
        occurred_at=event.occurred_at,
    )


def create_app(engine: Engine | None = None, settings: Settings | None = None) -> FastAPI:
    resolved_settings = settings or get_settings()
    resolved_engine = engine or create_database_engine(resolved_settings.database_url)
    session_factory = create_session_factory(resolved_engine)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> Generator[None]:
        init_database(resolved_engine)
        yield

    app = FastAPI(title=resolved_settings.app_name, lifespan=lifespan)

    def get_session() -> Generator[Session]:
        yield from session_scope(session_factory)

    @app.get("/health", response_model=HealthRead)
    def health() -> HealthRead:
        return HealthRead(status="ok")

    @app.post(
        "/events/home",
        response_model=HomeEventRead,
        status_code=status.HTTP_201_CREATED,
    )
    def record_home_event(
        payload: HomeEventCreate,
        session: Annotated[Session, Depends(get_session)],
    ) -> HomeEventRead:
        event = HomeEventRepository(session).add(payload)
        return serialize_home_event(event)

    @app.get("/events/home", response_model=HomeEventList)
    def list_home_events(session: Annotated[Session, Depends(get_session)]) -> HomeEventList:
        events = HomeEventRepository(session).list_recent()
        return HomeEventList(items=[serialize_home_event(event) for event in events])

    return app
