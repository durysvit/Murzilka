# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from abc import ABC, abstractmethod
from features.search.dtos.declarant_dto import DeclarantDto


class DeclarantWriter(ABC):
    @abstractmethod
    async def save_declarants(self, declarants: list[DeclarantDto]) -> None:
        """Persist declarants and their declarations."""
        raise NotImplementedError
