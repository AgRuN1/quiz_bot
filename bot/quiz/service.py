from bot.quiz.repositories import AnswerRepository, StateRepository, QuestionRepository
from bot.quiz.schemas import ResultDTO


class QuizService:
    def __init__(
        self,
        state_repository: StateRepository,
        answer_repository: AnswerRepository,
        question_repository: QuestionRepository
    ):
        self.state_repository = state_repository
        self.answer_repository = answer_repository
        self.question_repository = question_repository

    async def get_question(self, user_id: int):
        state = await self.state_repository.get(user_id)
        if not state:
            await self.state_repository.add(user_id)
            state = 1
        return await self.question_repository.get(state)

    async def get_right_answer(self, state: int) -> str | None:
        question = await self.question_repository.get(state)
        if not question:
            return None
        answer = await self.answer_repository.get(question.correct_option)
        return answer.answer if answer else None


    async def answer(self, user_id: int, data: str) -> ResultDTO:
        state = await self.state_repository.get(user_id)
        text = ""
        if data == "right_answer":
            text = "Верно!"
        elif data == "wrong_answer":
            right_answer = await self.get_right_answer(state)
            right_answer = right_answer if right_answer else "Ответ не найден"
            text = f"Неправильно. Правильный ответ: {right_answer}!"
        questions_count = await self.question_repository.count()
        await self.state_repository.inc(user_id)
        return ResultDTO(text=text, is_last=(state >= questions_count))