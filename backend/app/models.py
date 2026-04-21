# backend/app/models.py
"""
SQLAlchemy ORM models for the Echo TMA backend.

This module defines the primary database schema used by the FastAPI
application.  All tables are created with PostgreSQL in mind and use
async SQLAlchemy 2.0 declarative syntax.
"""

from __future__ import annotations

import datetime
from typing import Optional

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    ForeignKey,
    JSON,
    Enum,
    BigInteger,
    Numeric,
    Index,
)
from sqlalchemy.orm import declarative_base, relationship

# Base for all ORM models
Base = declarative_base()

# ---------- User ----------
class User(Base):
    """Represents a Telegram user interacting with the bot."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    telegram_user_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String(32))
    first_name = Column(String(64))
    last_name = Column(String(64))
    language_code = Column(String(8))

    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.datetime.utcnow,
        onupdate=datetime.datetime.utcnow,
    )

    # Relationships
    chats = relationship("Chat", back_populates="user")
    balances = relationship("Balance", back_populates="user", uselist=False)
    facts = relationship("Fact", back_populates="user")

    def __repr__(self) -> str:
        return f"<User id={self.id} tg={self.telegram_user_id}>"

# ---------- Character ----------
class Character(Base):
    """Defines a virtual companion that users can chat with."""

    __tablename__ = "characters"

    id = Column(Integer, primary_key=True)
    name = Column(String(64), nullable=False)
    avatar_url = Column(String(256))
    short_bio = Column(String(256))
    system_prompt = Column(Text, nullable=False)
    price_to_unlock = Column(Numeric(10, 2), default=0)  # in gems
    is_free = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.datetime.utcnow,
        onupdate=datetime.datetime.utcnow,
    )

    # Relationships
    chats = relationship("Chat", back_populates="character")

    def __repr__(self) -> str:
        return f"<Character id={self.id} name={self.name}>"

# ---------- Chat ----------
class Chat(Base):
    """A conversation between a user and a character."""

    __tablename__ = "chats"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    character_id = Column(
        Integer, ForeignKey("characters.id"), nullable=False, index=True
    )
    started_at = Column(DateTime, default=datetime.datetime.utcnow)
    ended_at = Column(DateTime)
    status = Column(
        Enum("active", "finished", name="chat_status"), default="active"
    )

    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.datetime.utcnow,
        onupdate=datetime.datetime.utcnow,
    )

    # Relationships
    user = relationship("User", back_populates="chats")
    character = relationship("Character", back_populates="chats")
    messages = relationship("Message", back_populates="chat", cascade="all, delete-orphan")
    token_usages = relationship("TokenUsage", back_populates="chat", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Chat id={self.id} user={self.user_id} char={self.character_id}>"

# ---------- Message ----------
class Message(Base):
    """A single chat message sent by either the user or the bot."""

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey("chats.id"), nullable=False, index=True)
    sender = Column(
        Enum("user", "bot", name="message_sender"), nullable=False
    )
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    chat = relationship("Chat", back_populates="messages")

    def __repr__(self) -> str:
        return f"<Message id={self.id} chat={self.chat_id} sender={self.sender}>"

# ---------- Balance ----------
class Balance(Base):
    """Keeps track of a user's internal virtual currency."""

    __tablename__ = "balances"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    gems = Column(Numeric(12, 2), default=0)  # internal currency
    last_updated = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="balances")

    def __repr__(self) -> str:
        return f"<Balance id={self.id} user={self.user_id} gems={self.gems}>"

# ---------- Fact ----------
class Fact(Base):
    """Stores JSON facts extracted by the background worker."""

    __tablename__ = "facts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="facts")

    def __repr__(self) -> str:
        return f"<Fact id={self.id} user={self.user_id}>"

# ---------- TokenUsage ----------
class TokenUsage(Base):
    """Logs token usage per chat for billing/analytics."""

    __tablename__ = "token_usages"

    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey("chats.id"), nullable=False, index=True)
    tokens = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    chat = relationship("Chat", back_populates="token_usages")

    def __repr__(self) -> str:
        return f"<TokenUsage id={self.id} chat={self.chat_id} tokens={self.tokens}>"

# ---------- Indexes ----------
# Improve lookup speed for common queries
Index("ix_messages_chat_id_created", Message.chat_id, Message.created_at)
Index("ix_facts_user_id_created", Fact.user_id, Fact.created_at)
Index("ix_token_usages_chat_id_created", TokenUsage.chat_id, TokenUsage.created_at)

# End of file
