# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from features.search.api_clients.nacp_api_client import NacpApiClient
from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.organization_search_query_dto import (
    OrganizationSearchQueryDto,
)
from features.search.mappers.declaration_mapper import DeclarationMapper
from shared.base.declarant_reader import DeclarantReader
from shared.base.organization_declarant_reader import (
    OrganizationDeclarantReader,
)


class NacpDeclarantRepository(
    DeclarantReader,
    OrganizationDeclarantReader,
):
    def __init__(self, nacp_api_client: NacpApiClient) -> None:
        self._nacp_api_client = nacp_api_client

    async def find_declarations(
        self,
        declarant: DeclarantDto,
    ) -> list[DeclarantDto]:
        response = await self._nacp_api_client.fetch_declarations_by_full_name(
            declarant
        )
        raw_items = response.get("data", [])
        return DeclarationMapper.map_response_to_declarants(raw_items)

    async def find_by_organization(
        self,
        query: OrganizationSearchQueryDto,
    ) -> list[DeclarantDto]:
        response = (
            await self._nacp_api_client.fetch_declarations_by_organization_code(
                query.organization_code
            )
        )
        raw_items = response.get("data", [])
        return DeclarationMapper.map_response_to_declarants(
            raw_items,
            organization_code=query.organization_code,
        )
