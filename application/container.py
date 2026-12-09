# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from dependency_injector import containers, providers
from features.search.api_clients.nacp_api_client import NacpApiClient
from features.search.parsers.declarant_input_parser import DeclarantInputParser
from features.search.services.search_organization_declarants_service import (
    SearchOrganizationDeclarantsService
)
from features.search.ui.viewmodels.organization_search_viewmodel import (
    OrganizationSearchViewModel
)
from shared.db.sessions import create_db_engine, create_session_factory
from shared.ui.widgets.main_window import MainWindow
from features.search.repositories.nacp_declarant_repository import (
    NacpDeclarantRepository
)
from features.search.repositories.postgres_declarant_repository import (
    PostgresDeclarantRepository
)
from features.search.services.search_declarant_service import (
    SearchDeclarantService
)
from features.search.ui.viewmodels.main_window_viewmodel import (
    MainWindowViewModel
)
from features.search.services.declaration_difference_service import (
    DeclarationDifferenceService
)
from features.search.ui.widgets.declarant_summary_widget import (
    DeclarantSummaryWidget
)


class Container(containers.DeclarativeContainer):
    config = providers.Configuration()

    db_engine = providers.Singleton(
        create_db_engine,
        database_url=config.database_url,
    )

    session_factory = providers.Singleton(
        create_session_factory,
        engine=db_engine,
    )

    nacp_api_client = providers.Singleton(
        NacpApiClient,
        base_url=config.api_base_url,
        endpoint_path=config.endpoint_path,
        timeout=config.timeout,
    )

    nacp_declarant_repository = providers.Singleton(
        NacpDeclarantRepository,
        nacp_api_client=nacp_api_client,
    )

    postgres_declarant_repository = providers.Singleton(
        PostgresDeclarantRepository,
        session_factory=session_factory,
    )

    declarant_input_parser = providers.Singleton(
        DeclarantInputParser,
    )

    search_declarant_service = providers.Singleton(
        SearchDeclarantService,
        remote_repository=nacp_declarant_repository,
        storage_repository=postgres_declarant_repository,
    )

    main_window_viewmodel = providers.Factory(
        MainWindowViewModel,
        search_declarant_service=search_declarant_service,
        declarant_input_parser=declarant_input_parser,
    )
    
    declaration_diff_service = providers.Singleton(
        DeclarationDifferenceService,
    )
    
    declarant_summary_widget = providers.Factory(
        DeclarantSummaryWidget,
        diff_service=declaration_diff_service,
    )
    
    search_organization_declarants_service = providers.Singleton(
        SearchOrganizationDeclarantsService,
        remote_reader=nacp_declarant_repository,
        storage_writer=postgres_declarant_repository,
        storage_reader=postgres_declarant_repository,
    )
    
    organization_search_viewmodel = providers.Factory(
        OrganizationSearchViewModel,
        search_service=search_organization_declarants_service,
    )
    
    main_window = providers.Factory(
        MainWindow,
        view_model=main_window_viewmodel,
        summary_widget=declarant_summary_widget,
        organization_view_model=organization_search_viewmodel,
    )
