# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Any
from sqlalchemy import ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from shared.db.models.declarant_model import DeclarantModel
from shared.db.models.model_base import ModelBase


class DeclarationModel(ModelBase):
    __tablename__ = "declarations"
    __table_args__ = (
        UniqueConstraint("external_id", name="uq_declaration_external_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    declarant_id: Mapped[int] = mapped_column(
        ForeignKey("declarants.id", ondelete="CASCADE"),
        index=True,
    )
    external_id: Mapped[str | None] = mapped_column(String(128), nullable=True)
    declaration_date: Mapped[str | None] = mapped_column(
        String(64),
        nullable=True,
    )
    declaration_year: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        index=True,
    )
    declaration_type: Mapped[str | None] = mapped_column(
        String(128),
        nullable=True,
    )
    organization_code: Mapped[str | None] = mapped_column(
        String(64),
        nullable=True,
        index=True,
    )
    work_place_name: Mapped[str | None] = mapped_column(
        String(512),
        nullable=True,
    )
    work_post: Mapped[str | None] = mapped_column(
        String(512),
        nullable=True,
    )
    raw_payload: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB,
        nullable=True,
    )
    declarant: Mapped["DeclarantModel"] = relationship(
        back_populates="declarations"
    )
