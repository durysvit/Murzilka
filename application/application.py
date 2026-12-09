# Murzilka - monitoring and analysis of risks associated with declarants at
# the National Agency on Corruption Prevention of Ukraine.
#
# Copyright (C) 2026 durysvit
#
# Email argnullo@gmail.com.
#
# Version 0.0.0.
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""Application entry point module."""

import sys
import asyncio
from qasync import QEventLoop
from PySide6.QtWidgets import QApplication
from shared.db.sessions import init_database_schema
from .application_settings import ApplicationSettings
from .container import Container


def main() -> int:
    """Application entry point."""
    application = QApplication(sys.argv)

    loop = QEventLoop(application)
    asyncio.events.set_event_loop(loop)
    
    settings = ApplicationSettings.from_json_file("core/settings.json")
    
    container = Container()
    container.config.from_dict(settings.model_dump())

    main_window = container.main_window()
    main_window.show()

    with loop:
        loop.create_task(init_database_schema(container.db_engine()))
        return loop.run_forever()

if __name__ == "__main__":
    sys.exit(main())
