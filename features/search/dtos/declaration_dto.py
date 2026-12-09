# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional, Union
from pydantic import Field, field_validator, model_validator
from features.search.dtos.declaration_data_dto import DeclarationDataDto
from shared.base.domain_base_model_dto import DomainBaseModelDto

_DECLARATION_TYPE_LABELS: dict[int, str] = {
    1: "Щорічна",
    4: "Кандидата на посаду",
}


class DeclarationDto(DomainBaseModelDto):
    """
    Root aggregate for a public servant's declaration (NACP). Eliminates
    UI-specific 'step' concepts (step_1...step_16).
    """
    id: Optional[str] = Field(
        default=None,
        description="Unique declaration ID",
    )
    date: Optional[str] = Field(
        default=None,
        description="Reporting year",
        alias="date",
    )
    declaration_year: Optional[int] = Field(
        default=None,
        description="Reporting year",
    )
    declaration_type: Optional[str] = Field(
        default=None,
        description="Declaration type label",
    )
    data: Optional[DeclarationDataDto] = Field(
        default_factory=DeclarationDataDto,
    )

    @field_validator("declaration_type", mode="before")
    @classmethod
    def _coerce_declaration_type(
        cls,
        value: Optional[Union[str, int]],
    ) -> Optional[str]:
        if value is None:
            return None
        if isinstance(value, int):
            return _DECLARATION_TYPE_LABELS.get(value, str(value))
        text = value.strip()
        return text or None

    @model_validator(mode="after")
    def _populate_from_step_zero(self) -> "DeclarationDto":
        step_zero_data = (
            self.data.step_0.data
            if self.data and self.data.step_0 and self.data.step_0.data
            else None
        )
        if step_zero_data:
            if (
                self.declaration_year is None
                and step_zero_data.declaration_year is not None
            ):
                self.declaration_year = step_zero_data.declaration_year
            if step_zero_data.declaration_type:
                self.declaration_type = step_zero_data.declaration_type
        return self
