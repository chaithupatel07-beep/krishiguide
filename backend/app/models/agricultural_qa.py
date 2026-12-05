from typing import Optional, Any
from sqlalchemy import Integer, String, Text, Float, ForeignKey, JSON, Index, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base, TimestampMixin


class AgriculturalQA(Base, TimestampMixin):
    __tablename__ = "agricultural_qa"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    question_id: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    crop: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    category: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    topic: Mapped[str] = mapped_column(String(128), nullable=False, index=True)

    question_en: Mapped[str] = mapped_column(Text, nullable=False)
    answer_en: Mapped[str] = mapped_column(Text, nullable=False)
    question_te: Mapped[str] = mapped_column(Text, nullable=False)
    answer_te: Mapped[str] = mapped_column(Text, nullable=False)
    question_hi: Mapped[str] = mapped_column(Text, nullable=False)
    answer_hi: Mapped[str] = mapped_column(Text, nullable=False)

    source_document_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("documents.id", ondelete="SET NULL"), nullable=True, index=True
    )
    source_page: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    source_publisher: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    keywords: Mapped[Optional[Any]] = mapped_column(JSON, nullable=True)
    verification_status: Mapped[str] = mapped_column(String(32), default="verified", nullable=False, index=True)

    source_document = relationship("Document", foreign_keys=[source_document_id])
    followups = relationship(
        "QAFollowup",
        back_populates="qa_entry",
        cascade="all, delete-orphan",
        order_by="QAFollowup.id",
    )
    document_mappings = relationship(
        "QADocumentMapping",
        back_populates="qa_entry",
        cascade="all, delete-orphan",
        order_by="QADocumentMapping.relevance_score.desc()",
    )

    __table_args__ = (
        Index("ix_agricultural_qa_crop_category", "crop", "category"),
    )


class QAFollowup(Base):
    __tablename__ = "qa_followups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    question_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("agricultural_qa.question_id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    followup_en: Mapped[str] = mapped_column(Text, nullable=False)
    followup_te: Mapped[str] = mapped_column(Text, nullable=False)
    followup_hi: Mapped[str] = mapped_column(Text, nullable=False)

    qa_entry = relationship("AgriculturalQA", back_populates="followups")


class QADocumentMapping(Base):
    __tablename__ = "qa_document_mapping"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    question_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("agricultural_qa.question_id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    document_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    relevance_score: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)

    qa_entry = relationship("AgriculturalQA", back_populates="document_mappings")
    document = relationship("Document")

    __table_args__ = (
        UniqueConstraint("question_id", "document_id", name="uq_qa_document_mapping"),
    )
