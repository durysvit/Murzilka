# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from typing import Optional, Union
from pydantic import Field
from shared.base.domain_base_model_dto import DomainBaseModelDto


class DeclarationFirstStepDataDto(DomainBaseModelDto):
    """Raw declarant data returned inside NACP step_1."""
    country: Optional[Union[str, int]] = Field(
        default=None,
        alias="country"
    )
    community: Optional[str] = Field(
        default=None,
        alias="community"
    )
    district: Optional[str] = Field(
        default=None,
        alias="district"
    )
    region: Optional[str] = Field(
        default=None,
        alias="region"
    )
    city_type: Optional[str] = Field(
        default=None,
        alias="cityType"
    )
    city: Optional[str] = Field(
        default=None,
        alias="city"
    )
    work_place_code: Optional[Union[str, int]] = Field(
        default=None,
        alias="workPlaceEdrpou"
    )
    work_place_name: Optional[str] = Field(
        default=None,
        alias="workPlace",
        description = "Place of employment"
    )
    post_type: Optional[str] = Field(
        default=None,
        alias="postType"
    )
    post_category: Optional[str] = Field(
        default=None,
        alias="postCategory"
    )
    work_post: Optional[str] = Field(
        default=None,
        alias="workPost",
        description = "Position held"
    )
    public_person: Optional[str] = Field(
        default=None,
        alias="public_person"
    )
    # non_ukraine_identity: Optional[List[NonUkraineIdentity]] = Field(
    #     default_factory=NonUkraineIdentity,
    #     alias="non_ukraine_identity"
    # )
