from sqlalchemy import select, insert, func, update
from sqlalchemy.ext.asyncio import AsyncSession

from bot.quiz.models import QuizState, QuizQuestion, QuizAnswer


class BaseRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


class StateRepository(BaseRepository):
    model = QuizState

    async def get(self, user_id: int) -> int:
        query = select(self.model).filter_by(user_id=user_id)
        result = await self.session.execute(query)
        state = result.scalar()
        return state.question_index if state else 0

    async def add(self, user_id: int):
        query = insert(self.model).values(user_id=user_id, question_index=1)
        await self.session.execute(query)
        await self.session.commit()

    async def inc(self, user_id: int):
        query = update(self.model) \
            .filter_by(user_id=user_id) \
            .values(question_index=self.model.question_index + 1)
        await self.session.execute(query)
        await self.session.commit()



class AnswerRepository(BaseRepository):
    model = QuizAnswer

    async def get(self, answer_id: int) -> QuizAnswer | None:
        return await self.session.get(self.model, answer_id)


class QuestionRepository(BaseRepository):
    model = QuizQuestion

    async def get(self, question_id: int) -> QuizQuestion | None:
        return await self.session.get(self.model, question_id)

    async def count(self) -> int:
        query = select(func.count(QuizQuestion.id))
        result = await self.session.execute(query)
        return result.scalar()