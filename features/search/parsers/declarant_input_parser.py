# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from features.search.dtos.declarant_dto import DeclarantDto


class DeclarantInputParser:
    @staticmethod
    def parse(full_name: str) -> DeclarantDto:
        parts = full_name.split()

        return DeclarantDto(
            last_name=parts[0] if len(parts) > 0 else None,
            first_name=parts[1] if len(parts) > 1 else None,
            middle_name=parts[2] if len(parts) > 2 else None,
        )
