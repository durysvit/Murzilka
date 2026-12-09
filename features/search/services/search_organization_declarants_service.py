# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from features.search.dtos.declaration_search_dto import DeclarationSearchDto
from features.search.dtos.organization_search_query_dto import (
    OrganizationSearchQueryDto,
)
from shared.base.declarant_writer import DeclarantWriter
from shared.base.organization_declarant_reader import (
    OrganizationDeclarantReader,
)


class SearchOrganizationDeclarantsService:
    """Searches NACP API by organization code and persists in PostgreSQL."""

    def __init__(
        self,
        remote_reader: OrganizationDeclarantReader,
        storage_writer: DeclarantWriter,
        storage_reader: OrganizationDeclarantReader,
    ) -> None:
        self._remote_reader = remote_reader
        self._storage_writer = storage_writer
        self._storage_reader = storage_reader

    async def search_by_organization_code(
        self,
        query: OrganizationSearchQueryDto,
    ) -> list[DeclarationSearchDto]:
        fetched_declarants = await self._remote_reader.find_by_organization(
            query
        )

        if fetched_declarants:
            await self._storage_writer.save_declarants(fetched_declarants)

        stored_declarants = await self._storage_reader.find_by_organization(
            query
        )

        return [
            DeclarationSearchDto(
                declarant=item,
                declarations_count=len(item.declarations or []),
            )
            for item in stored_declarants
        ]
