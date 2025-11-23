from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dishka import FromDishka
from loguru import logger

from bot.quiz.service import QuizService
from bot.utils.keyboard import generate_options_keyboard


router = Router()

@router.message(Command("help"))
@router.message(Command("start"))
async def cmd_start(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="Начать игру"))
    logger.info(f"User started bot ID: {message.from_user.id}")
    await message.answer("Добро пожаловать в квиз!", reply_markup=builder.as_markup(resize_keyboard=True))


@router.message(F.text=="Начать игру")
@router.message(Command("quiz"))
async def cmd_quiz(message: Message, quiz: FromDishka[QuizService]):
    user_id = message.from_user.id
    question = await quiz.get_question(user_id)
    text = question.question
    if question.id == 1:
        text = f"Давайте начнем квиз! Первый вопрос: {text}"
    logger.info(f"User started quiz ID: {message.from_user.id}")
    kb = generate_options_keyboard(question.options, question.correct_option)
    await message.answer(text, reply_markup=kb)


@router.callback_query(F.data == "right_answer")
@router.callback_query(F.data == "wrong_answer")
async def answer_callback(callback: CallbackQuery, quiz: FromDishka[QuizService]):
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None
    )
    user_id = callback.from_user.id
    result = await quiz.answer(user_id, callback.data)
    await callback.message.answer(result.text)

    logger.info(f"User answered ID: {user_id}. {callback.data}")

    if result.is_last:
        await callback.message.answer("Это был последний вопрос. Квиз завершен!")
    else:
        question = await quiz.get_question(user_id)
        kb = generate_options_keyboard(question.options, question.correct_option)
        await callback.message.answer(question.question, reply_markup=kb)


@router.message(F.text)
async def default_message_handler(message: Message):
    await message.answer("Команда не распознана, введите /help для помощи")