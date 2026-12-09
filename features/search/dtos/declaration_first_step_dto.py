# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional, Union
from pydantic import Field
from shared.base.domain_base_model_dto import DomainBaseModelDto
from features.search.dtos.declaration_first_step_data_dto import (
    DeclarationFirstStepDataDto
)


class DeclarationFirstStepDto(DomainBaseModelDto):
    """Raw representation of NACP step_1."""
    data: DeclarationFirstStepDataDto = Field(
        default_factory=DeclarationFirstStepDataDto,
    )
    is_not_applicable: Optional[Union[int, bool]] = Field(
        default=None,
        alias='isNotApplicable',
    )
