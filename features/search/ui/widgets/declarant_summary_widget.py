# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from features.search.dtos.declaration_search_dto import DeclarationSearchDto
from features.search.services.declaration_difference_service import (
    DeclarationDifferenceService
)


class DeclarantSummaryWidget(QWidget):
    """Displays declarant summary and year-over-year declaration differences."""

    back_requested = Signal()

    def __init__(
        self,
        diff_service: DeclarationDifferenceService | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._diff_service = diff_service or DeclarationDifferenceService()
        self._init_ui()

    def _init_ui(self) -> None:
        root_layout = QVBoxLayout(self)

        top_bar = QHBoxLayout()
        self.back_button = QPushButton("← Back to declarants")
        self.back_button.clicked.connect(self.back_requested.emit)
        self.title_label = QLabel("Declarant Summary")
        title_font = self.title_label.font()
        title_font.setBold(True)
        title_font.setPointSize(title_font.pointSize() + 2)
        self.title_label.setFont(title_font)

        top_bar.addWidget(self.back_button)
        top_bar.addWidget(self.title_label)
        top_bar.addStretch()
        root_layout.addLayout(top_bar)

        self.summary_group = QGroupBox("Information about the declarant")
        form_layout = QFormLayout(self.summary_group)
        self._full_name_val = QLabel("—")
        self._declarant_id_val = QLabel("—")
        self._decl_count_val = QLabel("—")
        self._years_range_val = QLabel("—")
        self._location_val = QLabel("—")
        self._post_category_val = QLabel("—")
        self._latest_place_val = QLabel("—")
        self._latest_post_val = QLabel("—")

        form_layout.addRow("Full Name:", self._full_name_val)
        form_layout.addRow("Declarant ID:", self._declarant_id_val)
        form_layout.addRow("Total declarations:", self._decl_count_val)
        form_layout.addRow("Period (years):", self._years_range_val)
        form_layout.addRow("Region / city:", self._location_val)
        form_layout.addRow("Job category:", self._post_category_val)
        form_layout.addRow("Current place of employment:", self._latest_place_val)
        form_layout.addRow("Current position:", self._latest_post_val)
        root_layout.addWidget(self.summary_group)

        self.diff_group = QGroupBox(
            "Declarations and year-over-year differences"
        )
        diff_layout = QVBoxLayout(self.diff_group)

        self.diff_table = QTableWidget()
        self.diff_table.setColumnCount(7)
        self.diff_table.setHorizontalHeaderLabels(
            [
                "Year",
                "Comparison with",
                "Type",
                "Date of submission",
                "Place of work",
                "Job title",
                "Age difference",
            ]
        )
        self.diff_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.diff_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        self.diff_table.horizontalHeader().setStretchLastSection(True)
        diff_layout.addWidget(self.diff_table)
        root_layout.addWidget(self.diff_group)

    def set_search_result(self, search_item: DeclarationSearchDto) -> None:
        summary = self._diff_service.build_summary(search_item)
        self.title_label.setText(f"Summary: {summary.full_name}")

        self._full_name_val.setText(summary.full_name)
        self._declarant_id_val.setText(summary.declarant_id)
        self._decl_count_val.setText(str(summary.declarations_total))
        self._years_range_val.setText(summary.years_range)
        self._location_val.setText(summary.location)
        self._post_category_val.setText(summary.post_category)
        self._latest_place_val.setText(summary.latest_work_place)
        self._latest_post_val.setText(summary.latest_work_post)

        rows = self._diff_service.build_year_differences(search_item)
        self.diff_table.clearContents()
        self.diff_table.setRowCount(len(rows))

        for row_idx, item in enumerate(rows):
            values = [
                item.year_label,
                item.compared_to_year_label,
                item.declaration_type,
                item.submission_date,
                item.work_place,
                item.work_post,
                item.diff_summary,
            ]
            for col_idx, text in enumerate(values):
                self.diff_table.setItem(
                    row_idx,
                    col_idx,
                    QTableWidgetItem(text)
                )