from typing import AsyncIterable

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from bot.config.settings import database_settings
from bot.quiz.repositories import AnswerRepository, QuestionRepository, StateRepository
from bot.quiz.service import QuizService

BotProvider = Provider(scope=Scope.REQUEST)
BotProvider.provide(AnswerRepository)
BotProvider.provide(QuestionRepository)
BotProvider.provide(StateRepository)
BotProvider.provide(QuizService)

class SessionProvider(Provider):
    @provide(scope=Scope.REQUEST)
    async def get_session_maker(self) -> async_sessionmaker[AsyncSession]:
        engine = create_async_engine(
            url=database_settings.database_url,
            echo=database_settings.DB_ECHO_LOG
        )
        return async_sessionmaker(engine)

    @provide(scope=Scope.REQUEST)
    async def get_session(self, session_maker: async_sessionmaker[AsyncSession]) -> AsyncIterable[AsyncSession]:
        async with session_maker() as session:
            yield session