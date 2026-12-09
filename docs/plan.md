# Implementation Plan

This plan defines implementation stages only. No stage is executed yet.

## Stage 0 - Project foundation and architecture skeleton

Goal: prepare a compliant baseline aligned with architecture rules.

- Create required project structure for `composition/`, `presentation/`,
  `application/`, `domain/`, `infrastructure/`, `config/`, and `tests/`.
- Configure dependencies for Python 3.13+, PySide6, httpx, Pydantic v2,
  pytest, and Ruff/Black.
- Add configuration loading from `config/settings.json` and initialize
  structured logging into `logs/` (one file per run).
- Implement bootstrap/container setup for dependency injection
  (no global singleton services).
- Define coding/linting/testing baseline (PEP 8, max line length 79,
  Ruff, Black, pytest).

Exit criteria:
- Application starts through `composition/main.py` with bootstrap wiring.
- All core modules follow naming/layer rules and import boundaries.

## Stage 1 - Domain and application contracts for search flow

Goal: establish business-safe abstractions before infrastructure/UI.

- Define domain entities/value objects for declarant search and summary
  data.
- Define domain/application interfaces for repositories and search
  use cases.
- Implement application services/use cases for:
  - EDRPOU-based search (US-001),
  - filtering new candidates on current result set (US-002),
  - loading declarant summary details and external link (US-003).
- Add validation rules for input EDRPOU format in application/domain
  layer.
- Define DTOs used between application and presentation.

Exit criteria:
- All three user stories have clear use-case contracts and DTOs.
- No UI or HTTP code exists in domain/application layers.

## Stage 2 - Infrastructure API layer and repositories

Goal: integrate NACP API with strict model validation and mapping.

- Implement API client with `httpx` (HTTPS, SSL verification, timeout,
  centralized error handling).
- For each used endpoint create:
  - request model,
  - response model,
  - mapper,
  - service.
- Validate all API responses with Pydantic v2 models before passing data
  forward.
- Implement repository classes that adapt API services to application
  interfaces.
- Add infrastructure-level exception translation and logging for external
  operations.

Exit criteria:
- Repositories return validated, mapped data to application layer.
- No raw JSON dictionaries leak into presentation.

## Stage 3 - Presentation layer (Qt Widgets + MVVM)

Goal: deliver user-facing flows with strict UI responsibility boundaries.

- Build main window/page for EDRPOU input and search action.
- Build result table view to display matching declarants.
- Add ViewModel properties/commands for search, filter toggle, and item
  selection.
- Implement "new candidates" filter as a ViewModel-driven state update.
- Implement summary dialog/panel with key fields and official page link.
- Open official declaration page in default browser via infrastructure/
  service abstraction.
- Add loading indicators for operations over 300 ms and keep long-running
  operations off UI thread.

Exit criteria:
- US-001, US-002, and US-003 are available end-to-end in UI.
- UI contains no business logic and no direct HTTP calls.

## Stage 4 - Error handling, resilience, and UX polish

Goal: make behavior robust for real API conditions.

- Standardize user-facing error messages for validation, network, timeout,
  and empty-result cases.
- Ensure all external operations are wrapped with explicit exception
  handling (no ignored exceptions, no empty `except`).
- Improve state transitions in ViewModels (idle/loading/success/empty/
  error).
- Add retry/cancellation points where appropriate for network actions.

Exit criteria:
- Failure modes are predictable, logged, and user-friendly.

## Stage 5 - Testing and quality gates

Goal: enforce reliability and architectural compliance.

- Unit tests for domain rules, use cases, and mappers.
- Integration/API tests for infrastructure services and repositories.
- ViewModel tests for command behavior and state transitions.
- Add architecture-focused checks for forbidden dependencies
  (e.g., presentation -> infrastructure direct coupling).
- Reach at least 80% test coverage.

Exit criteria:
- Test suites pass with required coverage threshold.
- Core acceptance criteria for US-001/002/003 are verified.

## Stage 6 - Packaging readiness and documentation sync

Goal: prepare the desktop app for stable delivery and maintainability.

- Finalize runtime configuration defaults and environment-safe settings.
- Validate logging, file paths, and startup behavior on Windows 11.
- Prepare basic packaging/distribution workflow for desktop delivery.
- Update project docs if architectural decisions or structure changed
  during implementation.

Exit criteria:
- Build is runnable as a desktop deliverable.
- Documentation and implementation remain aligned.
