# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Any, Self
import httpx
from features.search.dtos.declarant_dto import DeclarantDto
from shared.base.api_client import ApiClient


class NacpApiClient(ApiClient):
    """Client for interactions with National Agency on Corruption Prevention API."""

    def __init__(
        self,
        base_url: str,
        endpoint_path: str,
        timeout: float = 10.0,
    ) -> None:
        self._endpoint_path = endpoint_path
        self._http_client = httpx.AsyncClient(
            base_url=base_url,
            timeout=timeout,
        )

    async def fetch_declarations_by_full_name(
        self,
        declarant: DeclarantDto,
    ) -> dict[str, Any]:
        """Fetch declaration data by declarant full name."""
        parameters = self._build_name_search_parameters(declarant)
        response = await self._http_client.get(
            self._endpoint_path,
            params=parameters,
        )
        response.raise_for_status()
        return response.json()

    async def fetch_declarations_by_organization_code(
        self,
        organization_code: str,
    ) -> dict[str, Any]:
        """Fetch declaration data filtered by organization register code."""
        normalized_code = organization_code.strip()
        parameters = {"workPlaceEdrpou": normalized_code}
        response = await self._http_client.get(
            self._endpoint_path,
            params=parameters,
        )
        response.raise_for_status()
        return response.json()

    @staticmethod
    def _build_name_search_parameters(
        declarant: DeclarantDto,
    ) -> dict[str, str]:
        name_parts = [
            part.strip()
            for part in (
                declarant.last_name,
                declarant.first_name,
                declarant.middle_name,
            )
            if part and part.strip()
        ]
        return {"query": " ".join(name_parts)}

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exception_type: Any,
        exception_value: Any,
        traceback: Any,
    ) -> None:
        await self.close()

    async def close(self) -> None:
        if not self._http_client.is_closed:
            await self._http_client.aclose()
