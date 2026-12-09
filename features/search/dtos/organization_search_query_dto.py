# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from pydantic import Field
from shared.base.domain_base_model_dto import DomainBaseModelDto


class OrganizationSearchQueryDto(DomainBaseModelDto):
    """Query parameters for searching declarants by organization code."""

    organization_code: str = Field(
        min_length=1,
        description="Organization register code (workPlaceEdrpou)",
    )
