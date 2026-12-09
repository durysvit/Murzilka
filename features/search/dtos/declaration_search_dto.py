# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional
from pydantic import BaseModel, Field
from features.search.dtos.declarant_dto import DeclarantDto


class DeclarationSearchDto(BaseModel):
    declarant: DeclarantDto = Field(
        default_factory=DeclarantDto,
    )
    declarations_count: Optional[int] = Field(
        default=0,
    )
