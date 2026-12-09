# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.declaration_search_dto import DeclarationSearchDto
from shared.base.declarant_reader import DeclarantReader
from shared.base.declarant_repository import DeclarantRepository


class SearchDeclarantService:
    """Searches NACP API, persists results in PostgreSQL, and reads from PostgreSQL."""

    def __init__(
        self,
        remote_repository: DeclarantReader,
        storage_repository: DeclarantRepository,
    ) -> None:
        self._remote_repository = remote_repository
        self._storage_repository = storage_repository

    async def search_declarant(
        self,
        declarant: DeclarantDto,
    ) -> list[DeclarationSearchDto]:
        fetched_declarants = await self._remote_repository.find_declarations(
            declarant
        )

        if fetched_declarants:
            await self._storage_repository.save_declarants(fetched_declarants)

        stored_declarants = await self._storage_repository.find_declarations(
            declarant
        )

        return [
            DeclarationSearchDto(
                declarant=item,
                declarations_count=len(item.declarations or []),
            )
            for item in stored_declarants
        ]
