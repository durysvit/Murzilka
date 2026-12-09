# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from sqlalchemy import String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .model_base import ModelBase


class DeclarantModel(ModelBase):
    __tablename__ = "declarants"
    __table_args__ = (
        UniqueConstraint(
            "last_name",
            "first_name",
            "middle_name",
            name="uq_declarant_full_name",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    external_id: Mapped[str | None] = mapped_column(
        String(128),
        index=True,
        nullable=True
    )
    last_name: Mapped[str] = mapped_column(String(128), index=True)
    first_name: Mapped[str] = mapped_column(String(128), index=True)
    middle_name: Mapped[str | None] = mapped_column(String(128), nullable=True)

    declarations: Mapped[list["DeclarationModel"]] = relationship(
        back_populates="declarant",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
