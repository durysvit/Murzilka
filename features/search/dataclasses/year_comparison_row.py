# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from dataclasses import dataclass


@dataclass(frozen=True)
class YearComparisonRow:
    year_label: str
    compared_to_year_label: str
    declaration_type: str
    submission_date: str
    work_place: str
    work_post: str
    diff_summary: str
