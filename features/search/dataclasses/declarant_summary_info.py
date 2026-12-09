# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from dataclasses import dataclass


@dataclass(frozen=True)
class DeclarantSummaryInfo:
    full_name: str
    declarant_id: str
    declarations_total: int
    years_range: str
    latest_work_place: str
    latest_work_post: str
    location: str
    post_category: str
