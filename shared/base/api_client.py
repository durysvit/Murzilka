# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from abc import ABC, abstractmethod
from typing import Any, Self
from features.search.dtos.declarant_dto import DeclarantDto


class ApiClient(ABC):
    @abstractmethod
    def __init__(
        self,
        base_url: str,
        endpoint_path: str,
        timeout: float = 10.0,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def fetch_declarations_by_full_name(
        self,
        declarant: DeclarantDto,
    ) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def fetch_declarations_by_organization_code(
        self,
        organization_code: str,
    ) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def __aenter__(self) -> Self:
        raise NotImplementedError

    @abstractmethod
    async def __aexit__(
        self,
        exception_type: Any,
        exception_value: Any,
        traceback: Any,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def close(self) -> None:
        raise NotImplementedError
