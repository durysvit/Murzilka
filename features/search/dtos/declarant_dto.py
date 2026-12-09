# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import List, Optional
from pydantic import Field
from features.search.dtos.declaration_dto import DeclarationDto
from shared.base.domain_base_model_dto import DomainBaseModelDto


class DeclarantDto(DomainBaseModelDto):
    """DeclarantDto details (Public servant information)."""
    id: Optional[str] = Field(
        default=None,
        description="Unique declaration ID",
        alias="user_declarant_id"
    )
    last_name: Optional[str] = Field(
        default=None,
        alias="lastname"
    )
    first_name: Optional[str] = Field(
        default=None,
        alias="firstname"
    )
    middle_name: Optional[str] = Field(
        default=None,
        alias="middlename"
    )
    declarations: Optional[List[DeclarationDto]] = Field(
        default_factory=list
    )
