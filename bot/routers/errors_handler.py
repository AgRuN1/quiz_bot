from aiogram import Router
from aiogram.types import ErrorEvent
from loguru import logger

router = Router()

@router.error()
async def error_handler(event: ErrorEvent):
    logger.critical(f"Critical error caused by {event.exception}", exc_info=True)