# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from pydantic import Field
from shared.base.domain_base_model_dto import DomainBaseModelDto
from features.search.dtos.declaration_first_step_dto import (
    DeclarationFirstStepDto
)
from features.search.dtos.declaration_zeroth_step_dto import (
    DeclarationZerothStepDto
)


class DeclarationDataDto(DomainBaseModelDto):
    """Raw declaration sections returned by the NACP API."""
    step_0: DeclarationZerothStepDto = Field(
        default_factory=DeclarationZerothStepDto,
    )
    step_1: DeclarationFirstStepDto = Field(
        default_factory=DeclarationFirstStepDto,
    )
