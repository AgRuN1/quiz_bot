import os
import sys

import uvloop
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from dishka import make_async_container
from dishka.integrations.aiogram import AiogramProvider, setup_dishka
from loguru import logger

from bot.config.settings import bot_settings, BASE_DIR
from bot.provider import BotProvider, SessionProvider
from bot.routers.commands import router as commands
from bot.routers.errors_handler import router as handlers


async def main():
    logger.add(sys.stdout, level="INFO", format="{time} {level} {message}")
    logger.add(os.path.join(BASE_DIR, "logs", "bot.log"), level="INFO", rotation="500 MB", compression="zip")

    main_menu_commands = [
        BotCommand(command="/help", description="Справка по работе бота"),
        BotCommand(command="/quiz", description="Начать викторину"),
    ]

    bot = Bot(token=bot_settings.API_TOKEN)
    await bot.set_my_commands(main_menu_commands)
    dp = Dispatcher()
    dp.include_router(commands)
    dp.include_router(handlers)
    container = make_async_container(
        SessionProvider(),
        BotProvider,
        AiogramProvider(),
    )
    setup_dishka(container=container, router=dp, auto_inject=True)
    logger.info("Bot initialized")
    await dp.start_polling(bot)


if __name__ == "__main__":
    uvloop.run(main())