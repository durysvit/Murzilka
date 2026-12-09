# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

import asyncio
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from features.search.dtos.declaration_search_dto import DeclarationSearchDto
from features.search.ui.viewmodels.organization_search_viewmodel import \
    OrganizationSearchViewModel
from features.search.ui.widgets.declarant_summary_widget import (
    DeclarantSummaryWidget
)
from features.search.ui.viewmodels.main_window_viewmodel import (
    MainWindowViewModel
)


class MainWindow(QMainWindow):
    def __init__(
            self,
            view_model: MainWindowViewModel,
            summary_widget: DeclarantSummaryWidget | None = None,
            organization_view_model: OrganizationSearchViewModel | None = None,
    ) -> None:
        super().__init__()
        self._view_model = view_model
        self._organization_view_model = organization_view_model
        self._summary_widget = summary_widget or DeclarantSummaryWidget(
            parent=self
        )
        self._results: list[DeclarationSearchDto] = []
        self._init_ui()
        self._init_organization_search_bar()
        self._bind_viewmodel()

    def _init_ui(self) -> None:
        self.search_layout = QHBoxLayout()
        self.search_line_edit = QLineEdit()
        self.search_line_edit.setPlaceholderText(
            "Search declarants by full name"
        )
        self.search_button = QPushButton()
        self.search_button.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.EditFind))
        self.search_layout.addWidget(self.search_line_edit)
        self.search_layout.addWidget(self.search_button)

        self.declarant_table_layout = QHBoxLayout()
        self.declarant_table = QTableWidget()
        self.declarant_table.setColumnCount(4)
        self.declarant_table.setHorizontalHeaderLabels(
            [
                "Declarant",
                "Decl-s qty.",
                "Work place",
                "Work post",
            ]
        )
        self.declarant_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.declarant_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.declarant_table.horizontalHeader().setStretchLastSection(True)
        self.declarant_table_layout.addWidget(self.declarant_table)

        self.search_page = QWidget()
        self.main_layout = QVBoxLayout(self.search_page)
        self.main_layout.addLayout(self.search_layout)
        self.main_layout.addLayout(self.declarant_table_layout)

        self.stacked_widget = QStackedWidget()
        self.stacked_widget.addWidget(self.search_page)
        self.stacked_widget.addWidget(self._summary_widget)
        self.setCentralWidget(self.stacked_widget)
    
    def _bind_viewmodel(self) -> None:
        self.search_button.clicked.connect(self._on_search_clicked)
        self.declarant_table.cellDoubleClicked.connect(
            self._on_declarant_row_double_clicked
        )
        self._summary_widget.back_requested.connect(self._on_back_requested)
        self._view_model.search_completed.connect(self._on_search_completed)
        self._view_model.search_failed.connect(self._on_search_failed)
        self._view_model.loading_changed.connect(self._on_loading_changed)
        
        if self._organization_view_model is not None:
            self._organization_view_model.search_completed.connect(
                self._on_search_completed
            )
            self._organization_view_model.search_failed.connect(
                self._on_search_failed
            )
            self._organization_view_model.loading_changed.connect(
                self._on_organization_loading_changed
            )

    def _on_search_clicked(self) -> None:
        full_name = self.search_line_edit.text().strip()
        if not full_name:
            return
        asyncio.create_task(self._view_model.search_declarant(full_name))

    def _on_declarant_row_double_clicked(self, row: int, _column: int) -> None:
        if 0 <= row < len(self._results):
            self._summary_widget.set_search_result(self._results[row])
            self.stacked_widget.setCurrentWidget(self._summary_widget)

    def _on_back_requested(self) -> None:
        self.stacked_widget.setCurrentWidget(self.search_page)

    def _on_search_completed(
        self,
        results: list[DeclarationSearchDto],
    ) -> None:
        self._results = results
        self.stacked_widget.setCurrentWidget(self.search_page)
        self.declarant_table.clearContents()
        self.declarant_table.setRowCount(len(results))

        for row, result in enumerate(results):
            declarant = result.declarant

            full_name = " ".join(
                part
                for part in (
                    declarant.last_name,
                    declarant.first_name,
                    declarant.middle_name,
                )
                if part
            )

            self.declarant_table.setItem(row, 0, QTableWidgetItem(full_name))
            self.declarant_table.setItem(
                row,
                1,
                QTableWidgetItem(str(result.declarations_count)),
            )

            if declarant.declarations and declarant.declarations[0].data:
                step_1_data = declarant.declarations[0].data.step_1.data
                self.declarant_table.setItem(
                    row,
                    2,
                    QTableWidgetItem(str(step_1_data.work_place_name or "")),
                )
                self.declarant_table.setItem(
                    row,
                    3,
                    QTableWidgetItem(str(step_1_data.work_post or "")),
                )

    def _on_search_failed(self, exception: str) -> None:
        QMessageBox.critical(
            self,
            "Error",
            exception,
            QMessageBox.StandardButton.Ok,
        )

    def _on_loading_changed(self, loading: bool) -> None:
        self.search_button.setEnabled(not loading)
        self.search_line_edit.setEnabled(not loading)
    
    def _init_organization_search_bar(self) -> None:
        self.organization_search_layout = QHBoxLayout()
        self.organization_code_input = QLineEdit()
        self.organization_code_input.setPlaceholderText(
            "Search declarants by organization code"
        )
        self.organization_search_button = QPushButton("Find by code")
        self.organization_search_layout.addWidget(
            self.organization_code_input
        )
        self.organization_search_layout.addWidget(
            self.organization_search_button
        )
        self.organization_search_button.clicked.connect(
            self._on_organization_search_clicked
        )
        self.main_layout.insertLayout(1, self.organization_search_layout)
    
    def _on_organization_search_clicked(self) -> None:
        organization_code = self.organization_code_input.text().strip()
        if not organization_code or self._organization_view_model is None:
            return
        asyncio.create_task(
            self._organization_view_model.search_by_organization_code(
                organization_code
            )
        )
    
    def _on_organization_loading_changed(self, is_loading: bool) -> None:
        self.organization_search_button.setEnabled(not is_loading)
        self.organization_code_input.setEnabled(not is_loading)