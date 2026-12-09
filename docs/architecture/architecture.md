# Project Architecture

## Architectural style

The project uses MVVM with strict layered architecture:
- Presentation;
- Application;
- Domain;
- Infrastructure.

Implemented scope:
- stage 0: foundation and bootstrap wiring;
- stage 1: domain/application contracts for core user stories.

Directory naming:
- `composition/` — startup and dependency wiring (not a layer).
- `application/` — Application layer (use cases, services, DTOs).

## Current structure

```text
composition/
    main.py
    bootstrap.py
    container.py
presentation/
    windows/
    dialogs/
    widgets/
    pages/
    viewmodels/
    resources/
        icons/
        images/
        styles/
        translations/
application/
    dto/
        declarant_dto.py
        declarant_summary_dto.py
    services/
        declarant_service.py
    use_cases/
        search_declarants_by_edrpou.py
        filter_new_candidates.py
        get_declarant_summary.py
domain/
    entities/
        declarant.py
    value_objects/
        edrpou.py
    interfaces/
        declarant_repository.py
    exceptions/
        validation_error.py
infrastructure/
    api/
        client.py
        endpoints/
        models/
        services/
        mappers/
    repositories/
        declarant_repository.py
    configuration/
        settings.py
    logging/
        logger_factory.py
    storage/
    export/
config/
    settings.json
    logging.json
tests/
    unit/
    integration/
    ui/
```

## 3. Stage 0 foundation

- Runtime configuration:
  - `Settings` are loaded from `config/settings.json`.
  - API base URL and timeout are externalized in config.
- Logging:
  - logging is configured from `config/logging.json`.
  - one log file per run is created in `logs/`.
- Dependency injection:
  - composition root is `composition/container.py`.
  - bootstrap entrypoint is `composition/bootstrap.py`.
  - UI classes are not creating services directly.
- Entry point:
  - `composition/main.py` initializes container and verifies startup wiring.
- Tooling baseline:
  - Python 3.13+, Black, Ruff, pytest configured in `pyproject.toml`.

## 4. Stage 1 contracts

### Domain

- `Edrpou` value object validates 8-digit EDRPOU input.
- Entities: `Declarant`, `DeclarantSummary`.
- Repository interface: `DeclarantRepository`.
- Domain exception: `DomainValidationError`.

### Application

- DTOs for presentation:
  - `DeclarantDto`
  - `DeclarantSummaryDto`
- Service: `DeclarantService`.
- Use cases:
  - `SearchDeclarantsByEdrpouUseCase`
  - `FilterNewCandidatesUseCase`
  - `GetDeclarantSummaryUseCase`

### Infrastructure status

- `NacpDeclarantRepository` is a Stage 0 placeholder to satisfy DI wiring.
- Real NACP API integration is deferred to Stage 2.

## 5. Dependency direction

- Presentation -> Application only.
- Application -> Domain abstractions.
- Infrastructure implements Domain interfaces.
- Domain has no dependencies on other layers.
- Presentation has no direct dependency on Infrastructure.

## 6. Requirements mapping status

- US-001: search-by-EDRPOU contract and validation are implemented.
- US-002: filter-new-candidates contract is implemented.
- US-003: declarant-summary contract is implemented.
- End-to-end UI and API execution are pending later stages.
