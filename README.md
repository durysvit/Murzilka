# Murzilka

Desktop application for searching, storing, viewing, and analyzing public asset declarations via the National Agency on Corruption Prevention (NACP) of Ukraine API.

Version: 0.0.0

## Features

Current:

- Search declarants by full name (last name, first name, middle name);
- Search declarants by organization register code (EDRPOU / `workPlaceEdrpou`);
- Local persistence and caching of declarants and declarations in PostgreSQL;
- Declarant summary view (full name, declarant ID, total declarations, reporting period, job category, current workplace and position);
- Year-over-year declaration comparison tracking changes in workplace, job title, and declaration type.

Planned:

- Filtering declarations by the "Candidate for a position" ("Кандидат на посаду") criterion;
- UI language switching;
- Automated risk analysis of declarants based on their declarations.

## Architecture

The project follows Feature-Sliced Design (FSD), MVVM, and Repository patterns with dependency injection:

- `application/` — Entry point, Qt/asyncio event loop integration, settings loader, and DI container;
- `features/search/` — Search domain slice containing NACP API client, input parsers, DTOs, mappers, remote/database repositories, business services, ViewModels, and summary widgets;
- `shared/` — Abstract repository/client interfaces, SQLAlchemy async database engine/models/URL builder, and the main window shell.

## Installation

Installation:

1. Ensure a PostgreSQL server is installed, running, and accessible with a created target database;
2. Download the compiled binary archive for Windows 11 from the Releases page and extract it;
3. Ensure the `core/` directory containing `settings.json` is located in the same working directory as the executable;
4. Run the executable. Database tables (`declarants`, `declarations`) are created automatically on startup.

## Configuration

Create `core/settings.json` relative to the executable directory:

```json
{
  "environment": "prod",
  "api_base_url": "[https://public-api.nazk.gov.ua](https://public-api.nazk.gov.ua)",
  "endpoint_path": "/v2/documents/list",
  "timeout": 10.0,
  "logs_dir": "logs",
  "logging_config_path": "core/logging.json"
}
```

Database connection parameters in `database_url` can be overridden via environment variables:

- `MURZILKA_DB_USER`;
- `MURZILKA_DB_PASSWORD`;
- `MURZILKA_DB_NAME`;
- `MURZILKA_DB_HOST`;
- `MURZILKA_DB_PORT`.

## Dependencies

Dependencies:

- Python 3.11+;
- PySide6 (Qt GUI);
- qasync (asyncio + Qt event loop integration);
- httpx (async HTTP client for NACP API);
- Pydantic v2 (settings and DTO validation);
- SQLAlchemy (async ORM) + async PostgreSQL driver (e.g., asyncpg);
- dependency-injector (IoC container);
- PostgreSQL 14+ (external database service).

## System Requirements

System Requirements:
- Windows 11.

## Usage

Database Setup
- Install and start [PostgreSQL](https://www.postgresql.org/) on Windows 11;
- Run the database creation script to create the target database;
- Run the environment variables script so the application can connect to PostgreSQL.

## Scripts

Scripts:

- Database creation script create_db.sql: creates the PostgreSQL database for the application. Run it against your PostgreSQL instance before starting the app;
- Tables creation script DDL.sql;
- Environment variables script set_env.ps1: sets `MURZILKA_DB_USER`, `MURZILKA_DB_PASSWORD`, `MURZILKA_DB_NAME`, `MURZILKA_DB_HOST`, and `MURZILKA_DB_PORT` in Windows 11. Run it in PowerShell before launching the binary (or persist via setx).

## Running the Search

Running the search:

1. Launch the application;
1. To search by person, enter the full name into the top search bar and click the search button;
1. To search by organization, enter the EDRPOU code into the second search bar and click Find by code;
1. Double-click any declarant row in the results table to open the summary and year-over-year comparison view;
1. Click ← Back to declarants to return to the search results.

## Known Issues

Known issues:

- Search by organization code (`workPlaceEdrpou`) works incorrectly: returned declaration lists can be incomplete. This issue is currently being investigated and fixed.

## Author

Github [durysvit](https://github.com/durysvit).

Email: argnullo@gmail.com.

## License

The code is distributed under the GNU GPLv3. See [LICENSE](./LICENSE).