# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from abc import ABC, abstractmethod
from features.search.dtos.declarant_dto import DeclarantDto


class DeclarantReader(ABC):
    @abstractmethod
    async def find_declarations(
        self,
        declarant: DeclarantDto,
    ) -> list[DeclarantDto]:
        """Find declarations for the given declarant."""
        raise NotImplementedError
