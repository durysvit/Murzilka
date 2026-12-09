# Architecture Rules

Version: 1.0

## 1. Purpose

This document defines mandatory architectural rules for the project.

Every source file, module, feature, and dependency shall comply with these rules.

These rules have higher priority than implementation decisions.

## 2. Target Platform

The application shall be developed as a desktop application.

Supported operating systems:

- Windows 10;
- Windows 11.

Future support may include:

- Linux;
- macOS.

## 3. Programming Language

Allowed:

- Python 3.13+;

Not Allowed:
- Python versions below 3.13.

## 4. Desktop Framework

Allowed:
- PySide6 (Qt6).

Not Allowed
- Tkinter;
- PyQt5;
- PyQt6;
- Kivy;
- wxPython;
- DearPyGui;
- Electron;
- JavaFX.

Reason — the application must use Qt because it provides:
- native desktop interface;
- mature ecosystem;
- long-term support;
- MVC compatibility;
- professional appearance.

## 5. User Interface

The interface shall use:
- Qt Widgets.

Not allowed:
- QML;
- Qt Quick.

Reason:
- Widgets provide better maintainability for enterprise software.

## 6. Dependency Management

Allowed:
- pip;
- uv;
- requirements files.

Not allowed:
- Conda;
- Poetry;
- Pipenv.

## 7. API Communication

Allowed
- httpx.

Not allowed:
- urllib;
- urllib3;
- requests;
- aiohttp (unless asynchronous communication becomes mandatory).

Reason:
- httpx provides;
- HTTP/2;
- timeout support;
- better API;
- sync/async compatibility.

## 8. Data Validation

Allowed:
- Pydantic v2.

Every API response shall be validated.

JSON dictionaries shall never be used directly inside UI components.

## 9. Serialization

Allowed:
- JSON;
- CSV;
- XML only if required by API.

## 10. Configuration

Configuration shall be stored in:
- config/;
- config/settings.json.

Not allowed:
- Hardcoded URLs;
- Hardcoded API endpoints;
- Hardcoded file paths.

## 11. Logging

Logging library:
- logging;
- Log levels:
  - DEBUG;
  - INFO;
  - WARNING;
  - ERROR;
  - CRITICAL;
- Logs stored in:
  - logs/.

*One log file per execution.*

## 12. Dependency Injection

Dependency Injection:
- Dependency Injection is mandatory;
- UI classes shall never create services directly;

Allowed:
- Constructor Injection;
- Factory;
- Container.

Not allowed:
- Global singleton services.

## 13. Architecture Pattern

Mandatory:
- MVVM; 
- Layers:
  - Presentation;
  - Application;
  - Domain;
  - Infrastructure.

The Presentation layer shall never communicate directly with Infrastructure.

## 14. Layer Responsibilities

Presentation:
- Views;
- Dialogs;
- Windows;
- Widgets;
- ViewModels;
- No business logic.

Application:
- Use Cases;
- Commands;
- Queries;
- Application Services;
- Coordinates business logic.

Domain:
- Entities;
- Value Objects;
- Interfaces;
- Business Rules;
- No UI;
- No HTTP;
- No database code.

Infrastructure:
- API clients;
- Configuration;
- Logging;
- File storage;
- Network;
- External integrations.

## 15. API Layer

API Layer:
- Every API endpoint shall have;
- Request Model;
- Response Model;
- Service;
- Mapper.

Example:

```text
api/
    declarations/
        client.py
        models.py
        mapper.py
        service.py
```

## 16. UI Rules

UI Rules:
- Business logic is prohibited inside;
- Views;
- Widgets;
- Dialogs;
- Windows;
- UI classes may only;
- Display data;
- Receive user input;
- Raise events.

## 17. ViewModel Rules

ViewModel Rules:
- may call Application Services;
- may expose properties;
- may expose commands;
- shall not call HTTP directly.

## 18. Services

Services:
- Business logic belongs only inside services;
- No duplicated logic;
- No UI code.

## 19. Repository Pattern

Repository Pattern:
- Repositories are mandatory for data access;
- UI;
- Service;
- Repository;
- API Client.

## 20. Exception Handling

Exception Handling:
- Every external operation shall handle exceptions;
- No empty except blocks;
- No ignored exceptions.

## 21. Directory Structure

Top-level directory names are distinct by role:

- `composition/` — composition root (entry point, bootstrap, DI container). Not the Application layer.
- `application/` — Application layer (use cases, services, DTOs).

```text
project/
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
        services/
        use_cases/
        commands/
        queries/
        dto/
    domain/
        entities/
        value_objects/
        interfaces/
        exceptions/
        validators/
    infrastructure/
        api/
            client.py
            endpoints/
            models/
            services/
            mappers/
        repositories/
        configuration/
        logging/
        storage/
        export/
    config/
        settings.json
        logging.json
    tests/
        unit/
        integration/
        ui/
    docs/
        requirements/
        architecture/
        api/
    scripts/
    logs/
    assets/
```

## 22. Naming Rules

Naming Rules:
- snake_case:
  - Directories;
  - Python files;
  - Methods;
  - Variables;
- PascalCase:
  - Classes;
- UPPER_CASE:
  - Constants.

## 23. Code Style

Code Style:
- Mandatory;
- PEP 8;
- Black formatting;
- Ruff linting;
- Maximum line length 79 characters.

## 24. Documentation

Documentation:
- Every public class shall contain;
- Docstring;
- Every public method shall contain;
- Docstring;
- Complex business logic shall be documented.

## 25. Testing

Testing:
- Framework: pytest;
- Coverage: minimum 80%;
- Required tests:
  - Unit;
  - Integration;
  - API;
  - ViewModel.

## 26. Forbidden Practices

Forbidden Practices — Not allowed:
- Global mutable state;
- Circular imports;
- Business logic inside UI;
- Direct HTTP calls from UI;
- Magic numbers;
- Magic strings;
- Duplicated code;
- God classes;
- Functions larger than 100 lines;
- Classes larger than 500 lines;
- Deep nesting (>4);
- Unused imports;
- Unused variables;
- Commented-out code;
- Dead code.

## 27. Third-party Libraries

Before adding a dependency, verify:
- Maintenance;
- License;
- Security;
- Community support;
- Last release date.

## 28. Performance Rules

Performance Rules:
- Avoid blocking UI thread;
- Long-running operations shall execute in background workers;
- Loading indicators are mandatory for operations longer than 300 ms.

## 29. Security Rules

Security Rules:
- HTTPS only;
- SSL verification enabled;
- No secrets inside source code;
- No API URLs hardcoded;
- No credentials committed to Git.

## 30. Future Extensibility

The architecture shall support:
- New API endpoints;
- Additional export formats;
- Localization;
- Offline cache;
- Authentication;
- Plugin modules;
- Additional desktop platforms;
- without major refactoring.

## Documentation

Project documentation is stored in:
- docs/requirements.md
- docs/architecture.md
- docs/architecture_rules.md

The architecture document must be updated whenever the project structure or architectural decisions change.