# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional
from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.declaration_dto import DeclarationDto
from features.search.dtos.declaration_search_dto import DeclarationSearchDto
from features.search.dataclasses.year_comparison_row import YearComparisonRow
from features.search.dataclasses.declarant_summary_info import \
    DeclarantSummaryInfo


class DeclarationDifferenceService:
    """Builds declarant summary and year-over-year differences."""

    def build_summary(self, search_item: DeclarationSearchDto) -> DeclarantSummaryInfo:
        declarant = search_item.declarant
        declarations = self._sorted_declarations(declarant.declarations or [])

        full_name = self._format_full_name(declarant)
        years = [
            d.declaration_year
            for d in declarations
            if d.declaration_year is not None
        ]
        if years:
            years_range = (
                f"{min(years)}–{max(years)}" if min(years) != max(years) else f"{years[0]}"
            )
        else:
            years_range = "—"

        latest = declarations[0] if declarations else None
        step_1 = self._extract_step_1(latest)

        work_place = (step_1.work_place_name if step_1 else None) or "—"
        work_post = (step_1.work_post if step_1 else None) or "—"
        post_category = (step_1.post_category if step_1 else None) or "—"

        location_parts = [
            part
            for part in (
                step_1.region if step_1 else None,
                step_1.city if step_1 else None,
            )
            if part
        ]
        location = ", ".join(location_parts) if location_parts else "—"

        return DeclarantSummaryInfo(
            full_name=full_name or "Not specified",
            declarant_id=declarant.id or "—",
            declarations_total=len(declarations),
            years_range=years_range,
            latest_work_place=work_place,
            latest_work_post=work_post,
            location=location,
            post_category=post_category,
        )

    def build_year_differences(
        self,
        search_item: DeclarationSearchDto,
    ) -> list[YearComparisonRow]:
        declarations = self._sorted_declarations(search_item.declarant.declarations or [])
        rows: list[YearComparisonRow] = []

        for index, current in enumerate(declarations):
            previous: Optional[DeclarationDto] = (
                declarations[index + 1] if index + 1 < len(declarations) else None
            )

            curr_year = (
                str(current.declaration_year)
                if current.declaration_year is not None
                else "Almost a year"
            )
            prev_year = (
                str(previous.declaration_year)
                if previous and previous.declaration_year is not None
                else ("Almost a year" if previous else "—")
            )

            curr_step1 = self._extract_step_1(current)
            prev_step1 = self._extract_step_1(previous)

            curr_place = (curr_step1.work_place_name if curr_step1 else None) or "—"
            curr_post = (curr_step1.work_post if curr_step1 else None) or "—"
            curr_type = current.declaration_type or "—"
            curr_date = (current.date or "")[:10] or "—"

            if previous is None:
                diff_text = "Base (earliest) declaration"
            else:
                changes: list[str] = []
                prev_place = (prev_step1.work_place_name if prev_step1 else None) or "—"
                prev_post = (prev_step1.work_post if prev_step1 else None) or "—"
                prev_type = previous.declaration_type or "—"

                if curr_place != prev_place:
                    changes.append(f"Place of work: «{prev_place}» → «{curr_place}»")
                if curr_post != prev_post:
                    changes.append(f"Job title: «{prev_post}» → «{curr_post}»")
                if curr_type != prev_type:
                    changes.append(f"Type: «{prev_type}» → «{curr_type}»")

                diff_text = "; ".join(changes) if changes else "No changes to key fields"

            rows.append(
                YearComparisonRow(
                    year_label=curr_year,
                    compared_to_year_label=prev_year,
                    declaration_type=curr_type,
                    submission_date=curr_date,
                    work_place=curr_place,
                    work_post=curr_post,
                    diff_summary=diff_text,
                )
            )

        return rows

    @staticmethod
    def _sorted_declarations(declarations: list[DeclarationDto]) -> list[DeclarationDto]:
        return sorted(
            declarations,
            key=lambda d: (
                d.declaration_year if d.declaration_year is not None else -1,
                d.date or "",
            ),
            reverse=True,
        )

    @staticmethod
    def _format_full_name(declarant: DeclarantDto) -> str:
        return " ".join(
            part.strip()
            for part in (
                declarant.last_name,
                declarant.first_name,
                declarant.middle_name,
            )
            if part and part.strip()
        )

    @staticmethod
    def _extract_step_1(declaration: Optional[DeclarationDto]):
        if (
            declaration
            and declaration.data
            and declaration.data.step_1
            and declaration.data.step_1.data
        ):
            return declaration.data.step_1.data
        return None