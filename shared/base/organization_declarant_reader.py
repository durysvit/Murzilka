# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from abc import ABC, abstractmethod
from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.organization_search_query_dto import (
    OrganizationSearchQueryDto,
)


class OrganizationDeclarantReader(ABC):
    @abstractmethod
    async def find_by_organization(
        self,
        query: OrganizationSearchQueryDto,
    ) -> list[DeclarantDto]:
        """Find declarants and their declarations by organization code."""
        raise NotImplementedError
