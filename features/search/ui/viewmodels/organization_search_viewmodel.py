# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from PySide6.QtCore import QObject, Signal
from features.search.dtos.organization_search_query_dto import (
    OrganizationSearchQueryDto,
)
from features.search.services.search_organization_declarants_service import (
    SearchOrganizationDeclarantsService,
)


class OrganizationSearchViewModel(QObject):
    search_completed = Signal(list)
    search_failed = Signal(str)
    loading_changed = Signal(bool)

    def __init__(
        self,
        search_service: SearchOrganizationDeclarantsService,
    ) -> None:
        super().__init__()
        self._search_service = search_service

    async def search_by_organization_code(
        self,
        organization_code: str,
    ) -> None:
        self.loading_changed.emit(True)
        try:
            query = OrganizationSearchQueryDto(
                organization_code=organization_code
            )
            results = await self._search_service.search_by_organization_code(
                query
            )
            self.search_completed.emit(results)
        except Exception as exception:
            self.search_failed.emit(str(exception))
        finally:
            self.loading_changed.emit(False)