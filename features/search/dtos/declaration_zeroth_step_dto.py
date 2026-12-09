# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from pydantic import Field
from features.search.dtos.declaration_zeroth_step_data_dto import (
    DeclarationZerothStepDataDto
)
from shared.base.domain_base_model_dto import DomainBaseModelDto


class DeclarationZerothStepDto(DomainBaseModelDto):
    """Raw representation of NACP step_0."""
    data: DeclarationZerothStepDataDto = Field(
        default_factory=DeclarationZerothStepDataDto,
    )
