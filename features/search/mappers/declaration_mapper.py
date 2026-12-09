# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from collections import defaultdict
from typing import Any, Optional
from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.declaration_dto import DeclarationDto


class DeclarationMapper:
    """Maps raw declaration payloads into domain declarant models."""

    @classmethod
    def map_many(
        cls,
        sources: list[Any],
    ) -> list[DeclarationDto]:
        """Map multiple raw declarations into domain representations."""
        return [cls.map(source) for source in sources]

    @classmethod
    def map(cls, source: Any) -> DeclarationDto:
        """Map one raw declaration into the domain representation."""
        return DeclarationDto(
            id=source.id,
            date=source.date,
            data=source.data,
        )

    @classmethod
    def map_response_to_declarants(
        cls,
        raw_items: list[dict[str, Any]],
        organization_code: Optional[str] = None,
    ) -> list[DeclarantDto]:
        """Group raw declarations by declarant, optionally by organization."""
        expected_code = (
            organization_code.strip() if organization_code else None
        )
        declarant_groups: dict[
            tuple[str, str, str],
            dict[str, Any],
        ] = defaultdict(
            lambda: {"info": None, "declarations": []}
        )

        for item in raw_items:
            if not isinstance(item, dict):
                continue

            first_step_data = (
                item.get("data", {})
                .get("step_1", {})
                .get("data", {})
            )
            item_organization_code = first_step_data.get("workPlaceEdrpou")
            if expected_code and not cls._codes_match(
                item_organization_code,
                expected_code,
            ):
                continue

            declaration = DeclarationDto.model_validate(item)

            last_name = first_step_data.get("lastname")
            first_name = first_step_data.get("firstname")
            middle_name = first_step_data.get("middlename")
            raw_declarant_identifier = item.get("user_declarant_id")
            declarant_identifier = (
                str(raw_declarant_identifier)
                if raw_declarant_identifier is not None
                else None
            )

            group_key = (
                str(last_name or "").strip().upper(),
                str(first_name or "").strip().upper(),
                str(middle_name or "").strip().upper(),
            )

            if declarant_groups[group_key]["info"] is None:
                declarant_groups[group_key]["info"] = {
                    "id": declarant_identifier,
                    "last_name": last_name,
                    "first_name": first_name,
                    "middle_name": middle_name,
                }

            declarant_groups[group_key]["declarations"].append(declaration)

        declarants: list[DeclarantDto] = []
        for group in declarant_groups.values():
            info = group["info"]
            if info is None:
                continue
            declarant = DeclarantDto(
                id=info["id"],
                last_name=info["last_name"],
                first_name=info["first_name"],
                middle_name=info["middle_name"],
                declarations=group["declarations"],
            )
            declarants.append(declarant)

        return declarants

    @staticmethod
    def _codes_match(
        actual_code: Any,
        expected_code: str,
    ) -> bool:
        if actual_code is None:
            return False
        normalized_actual = str(actual_code).strip()
        normalized_expected = expected_code.strip()
        if normalized_actual == normalized_expected:
            return True
        if normalized_actual.isdigit() and normalized_expected.isdigit():
            return int(normalized_actual) == int(normalized_expected)
        return False
