# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional, Union
from pydantic import Field
from shared.base.domain_base_model_dto import DomainBaseModelDto


class DeclarationZerothStepDataDto(DomainBaseModelDto):
    """Raw declaration metadata returned inside NACP step_0."""
    declaration_type: Optional[str] = Field(
        default=None,
    )
    declaration_year: Optional[int] = Field(
        default=None,
    )
    declaration_period: Optional[Union[str, int]] = Field(
        default=None,
    )
