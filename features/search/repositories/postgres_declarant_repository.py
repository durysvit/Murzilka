# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from features.search.dtos.declarant_dto import DeclarantDto
from features.search.dtos.declaration_dto import DeclarationDto
from features.search.dtos.organization_search_query_dto import (
    OrganizationSearchQueryDto,
)
from shared.base.declarant_repository import DeclarantRepository
from shared.base.organization_declarant_reader import (
    OrganizationDeclarantReader,
)
from shared.db.models.declarant_model import DeclarantModel
from shared.db.models.declaration_model import DeclarationModel


class PostgresDeclarantRepository(
    DeclarantRepository,
    OrganizationDeclarantReader,
):
    """PostgreSQL repository for reading and persisting declarants."""

    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession],
    ) -> None:
        self._session_factory = session_factory

    async def save_declarants(self, declarants: list[DeclarantDto]) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                for dto in declarants:
                    last_name = (dto.last_name or "").strip()
                    first_name = (dto.first_name or "").strip()
                    middle_name = (dto.middle_name or "").strip() or None

                    if not last_name and not first_name:
                        continue

                    stmt = select(DeclarantModel).where(
                        DeclarantModel.last_name == last_name,
                        DeclarantModel.first_name == first_name,
                        DeclarantModel.middle_name == middle_name,
                    )
                    db_declarant = (
                        await session.execute(stmt)
                    ).scalar_one_or_none()

                    if db_declarant is None:
                        db_declarant = DeclarantModel(
                            external_id=dto.id,
                            last_name=last_name,
                            first_name=first_name,
                            middle_name=middle_name,
                        )
                        session.add(db_declarant)
                        await session.flush()
                    elif dto.id and not db_declarant.external_id:
                        db_declarant.external_id = dto.id

                    existing_stmt = select(DeclarationModel).where(
                        DeclarationModel.declarant_id == db_declarant.id
                    )
                    existing_decls = (
                        (await session.execute(existing_stmt))
                        .scalars()
                        .all()
                    )
                    existing_decl_by_ext = {
                        decl.external_id: decl
                        for decl in existing_decls
                        if decl.external_id
                    }

                    for decl in dto.declarations or []:
                        step_1 = (
                            decl.data.step_1.data
                            if decl.data
                            and decl.data.step_1
                            and decl.data.step_1.data
                            else None
                        )
                        org_code = (
                            str(step_1.work_place_code).strip()
                            if step_1 and step_1.work_place_code is not None
                            else None
                        )
                        work_place = (
                            step_1.work_place_name if step_1 else None
                        )
                        work_post = step_1.work_post if step_1 else None

                        if decl.id and decl.id in existing_decl_by_ext:
                            existing = existing_decl_by_ext[decl.id]
                            existing.declaration_date = decl.date
                            existing.declaration_year = (
                                decl.declaration_year
                            )
                            existing.declaration_type = decl.declaration_type
                            existing.organization_code = (
                                org_code or existing.organization_code
                            )
                            existing.work_place_name = work_place
                            existing.work_post = work_post
                        else:
                            session.add(
                                DeclarationModel(
                                    declarant_id=db_declarant.id,
                                    external_id=decl.id,
                                    declaration_date=decl.date,
                                    declaration_year=decl.declaration_year,
                                    declaration_type=decl.declaration_type,
                                    organization_code=org_code,
                                    work_place_name=work_place,
                                    work_post=work_post,
                                )
                            )

    async def find_declarations(
        self,
        declarant: DeclarantDto,
    ) -> list[DeclarantDto]:
        async with self._session_factory() as session:
            stmt = select(DeclarantModel)

            if declarant.last_name:
                stmt = stmt.where(
                    DeclarantModel.last_name.ilike(
                        f"%{declarant.last_name.strip()}%"
                    )
                )
            if declarant.first_name:
                stmt = stmt.where(
                    DeclarantModel.first_name.ilike(
                        f"%{declarant.first_name.strip()}%"
                    )
                )
            if declarant.middle_name:
                stmt = stmt.where(
                    DeclarantModel.middle_name.ilike(
                        f"%{declarant.middle_name.strip()}%"
                    )
                )

            db_declarants = (await session.execute(stmt)).scalars().all()
            return await self._hydrate_declarants(session, db_declarants)

    async def find_by_organization(
        self,
        query: OrganizationSearchQueryDto,
    ) -> list[DeclarantDto]:
        organization_code = query.organization_code.strip()
        if not organization_code:
            return []

        async with self._session_factory() as session:
            decl_stmt = select(DeclarationModel).where(
                DeclarationModel.organization_code == organization_code
            )
            matching_decls = (
                (await session.execute(decl_stmt)).scalars().all()
            )
            matching_declarant_ids = {
                decl.declarant_id for decl in matching_decls
            }
            if not matching_declarant_ids:
                return []

            stmt = select(DeclarantModel).where(
                DeclarantModel.id.in_(matching_declarant_ids)
            )
            db_declarants = (await session.execute(stmt)).scalars().all()
            return await self._hydrate_declarants(
                session,
                db_declarants,
                organization_code=organization_code,
            )

    async def _hydrate_declarants(
        self,
        session: AsyncSession,
        db_declarants: list[DeclarantModel],
        organization_code: str | None = None,
    ) -> list[DeclarantDto]:
        result: list[DeclarantDto] = []
        for item in db_declarants:
            decl_stmt = select(DeclarationModel).where(
                DeclarationModel.declarant_id == item.id
            )
            db_decls = (await session.execute(decl_stmt)).scalars().all()

            decl_dtos: list[DeclarationDto] = []
            for decl in db_decls:
                dto_decl = DeclarationDto(
                    id=decl.external_id,
                    date=decl.declaration_date,
                    declaration_year=decl.declaration_year,
                    declaration_type=decl.declaration_type,
                )
                if (
                    dto_decl.data
                    and dto_decl.data.step_1
                    and dto_decl.data.step_1.data
                ):
                    dto_decl.data.step_1.data.work_place_name = (
                        decl.work_place_name
                    )
                    dto_decl.data.step_1.data.work_post = decl.work_post
                    dto_decl.data.step_1.data.work_place_code = (
                        decl.organization_code or organization_code
                    )
                decl_dtos.append(dto_decl)

            result.append(
                DeclarantDto(
                    id=item.external_id or str(item.id),
                    last_name=item.last_name,
                    first_name=item.first_name,
                    middle_name=item.middle_name,
                    declarations=decl_dtos,
                )
            )

        return result
