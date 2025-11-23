from __future__ import annotations

from sqlalchemy import Integer, Text, ForeignKey
from sqlalchemy.orm import Mapped, DeclarativeBase, relationship, mapped_column


class Base(DeclarativeBase):
    pass


class QuizState(Base):
    __tablename__ = 'quiz_state'
    user_id: Mapped[int] = mapped_column(Integer(), primary_key=True, autoincrement=True)
    question_index: Mapped[int] = mapped_column(Integer())


class QuizQuestion(Base):
    __tablename__ = 'quiz_questions'
    id: Mapped[int] = mapped_column(Integer(), primary_key=True, autoincrement=True)
    correct_option: Mapped[int] = mapped_column(Integer(), nullable=False)
    question: Mapped[str] = mapped_column(Text(), nullable=False)
    options: Mapped[list[QuizAnswer]] = relationship(
        "QuizAnswer",
        back_populates="question",
        lazy="selectin"
    )


class QuizAnswer(Base):
    __tablename__ = 'quiz_answers'
    id: Mapped[int] = mapped_column(Integer(), primary_key=True, autoincrement=True)
    answer: Mapped[str] = mapped_column(Text(), nullable=False)
    question_id: Mapped[int] = mapped_column(ForeignKey('quiz_questions.id'), nullable=False)
    question: Mapped[QuizQuestion] = relationship(
        "QuizQuestion",
        back_populates="options",
        lazy="joined",
        uselist=False
    )