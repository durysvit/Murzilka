# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from pydantic import BaseModel, ConfigDict


class DomainBaseModelDto(BaseModel):
    """
    ModelBase class for all Pydantic v2 domain models supporting aliases and JSON
    key imports.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        str_strip_whitespace=True,
        extra="ignore"
    )
