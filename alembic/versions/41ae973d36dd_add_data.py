"""add data

Revision ID: 41ae973d36dd
Revises: 6e26dcd7f7c8
Create Date: 2025-11-22 21:35:59.803528

"""
from typing import Sequence, Union

from alembic import op
from sqlalchemy import table, column

# revision identifiers, used by Alembic.
revision: str = '41ae973d36dd'
down_revision: Union[str, Sequence[str], None] = '6e26dcd7f7c8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    questions = table(
        'quiz_questions',
        column('id'),
        column('correct_option'),
        column('question')
    )
    answers = table(
        'quiz_answers',
        column('id'),
        column('question_id'),
        column('answer')
    )
    op.bulk_insert(questions, [
        {'id': 1, 'correct_option': 1, 'question': "Что такое Python?"},
        {'id': 2, 'correct_option': 5, 'question': "Какой тип данных используется для хранения целых чисел?"},
        {'id': 3, 'correct_option': 11, 'question': "Какой из следующих типов данных в Python неизменяем?"},
        {'id': 4, 'correct_option': 14, 'question': "В каком случае используется ключевое слово yield в Python?"},
        {'id': 5, 'correct_option': 18, 'question': "Что означает аббревиатура MRO в контексте Python?"},
        {'id': 6, 'correct_option': 23, 'question': "Что такое PEP в контексте Python?"},
        {'id': 7, 'correct_option': 26, 'question': "Что такое GIL в Python?"},
        {'id': 8, 'correct_option': 30, 'question': "Какой паттерн позволяет объекту изменять своё поведение в зависимости от внутреннего состояния?"},
        {'id': 9, 'correct_option': 33, 'question': "Что такое Dependency Injection ?"},
        {'id': 10, 'correct_option': 37, 'question': "Что такое метакласс в Python?"}
    ])

    op.bulk_insert(answers, [
        {'id': 1, 'question_id': 1, 'answer': "Язык программирования"},
        {'id': 2, 'question_id': 1, 'answer': "Тип данных"},
        {'id': 3, 'question_id': 1, 'answer': "Музыкальный инструмент"},
        {'id': 4, 'question_id': 1, 'answer': "Язык программирования"},
        {'id': 5, 'question_id': 2, 'answer': "int"},
        {'id': 6, 'question_id': 2, 'answer': "float"},
        {'id': 7, 'question_id': 2, 'answer': "str"},
        {'id': 8, 'question_id': 2, 'answer': "natural"},
        {'id': 9, 'question_id': 3, 'answer': "list"},
        {'id': 10, 'question_id': 3, 'answer': "dict"},
        {'id': 11, 'question_id': 3, 'answer': "tuple"},
        {'id': 12, 'question_id': 3, 'answer': "set"},
        {'id': 13, 'question_id': 4, 'answer': "Для определения декоратора"},
        {'id': 14, 'question_id': 4, 'answer': "Для создания генератора"},
        {'id': 15, 'question_id': 4, 'answer': "Для вызова конструктора класса"},
        {'id': 16, 'question_id': 4, 'answer': "Для остановки цикла"},
        {'id': 17, 'question_id': 5, 'answer': "Memory Resource Optimization"},
        {'id': 18, 'question_id': 5, 'answer': "Method Resolution Order"},
        {'id': 19, 'question_id': 5, 'answer': "Module Run Operation"},
        {'id': 20, 'question_id': 5, 'answer': "Managed Runtime Object"},
        {'id': 21, 'question_id': 6, 'answer': "Система управления пакетами"},
        {'id': 22, 'question_id': 6, 'answer': "Стандарт оформления кода"},
        {'id': 23, 'question_id': 6, 'answer': "Документ с предложениями по улучшению языка"},
        {'id': 24, 'question_id': 6, 'answer': "Инструмент для тестирования"},
        {'id': 25, 'question_id': 7, 'answer': "Глобальный интерфейс логирования"},
        {'id': 26, 'question_id': 7, 'answer': "Глобальная блокировка интерпретатора"},
        {'id': 27, 'question_id': 7, 'answer': "Генератор итераторов уровня"},
        {'id': 28, 'question_id': 7, 'answer': "Глубокая интеграция с Linux"},
        {'id': 29, 'question_id': 8, 'answer': "Command"},
        {'id': 30, 'question_id': 8, 'answer': "State"},
        {'id': 31, 'question_id': 8, 'answer': "Memento"},
        {'id': 32, 'question_id': 8, 'answer': "Template Method"},
        {'id': 33, 'question_id': 9, 'answer': "Механизм передачи зависимостей внутрь объекта извне, а не создания их внутри"},
        {'id': 34, 'question_id': 9, 'answer': "Механизм автоматического обновления зависимостей"},
        {'id': 35, 'question_id': 9, 'answer': "Способ шифрования данных при передаче"},
        {'id': 36, 'question_id': 9, 'answer': "Метод уменьшения количества зависимостей в проекте"},
        {'id': 37, 'question_id': 10, 'answer': "Класс, который может создавать другие классы"},
        {'id': 38, 'question_id': 10, 'answer': "Класс, который наследуется от object"},
        {'id': 39, 'question_id': 10, 'answer': "Класс, используемый только для тестирования"},
        {'id': 40, 'question_id': 10, 'answer': "Класс, который нельзя наследовать"}
    ])


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(
        """
            TRUNCATE TABLE quiz_questions;
            TRUNCATE TABLE quiz_answers;
        """
    )
