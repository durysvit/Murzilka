# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from PySide6.QtCore import QObject, Signal
from features.search.parsers.declarant_input_parser import DeclarantInputParser
from features.search.services.search_declarant_service import (
    SearchDeclarantService
)


class MainWindowViewModel(QObject):
    search_completed = Signal(list)
    search_failed = Signal(str)
    loading_changed = Signal(bool)

    def __init__(
        self,
        search_declarant_service: SearchDeclarantService,
        declarant_input_parser: DeclarantInputParser,
    ) -> None:
        super().__init__()
        self._search_declarant_service = search_declarant_service
        self._declarant_input_parser = declarant_input_parser

    async def search_declarant(self, full_name: str) -> None:
        self.loading_changed.emit(True)

        try:
            declarant = self._declarant_input_parser.parse(full_name)

            results = await self._search_declarant_service.search_declarant(
                declarant
            )

            self.search_completed.emit(results)
        except Exception as exception:
            self.search_failed.emit(str(exception))
        finally:
            self.loading_changed.emit(False)
