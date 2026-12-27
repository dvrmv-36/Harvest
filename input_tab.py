from datetime import date
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout, QComboBox, QSpinBox, QDoubleSpinBox,
    QPushButton, QMessageBox, QRadioButton, QButtonGroup, QHBoxLayout,
    QGroupBox
)
from database import save_record
from calculations import calculate_need


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        self.calculated = None
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)

        form_box = QGroupBox("Исходные данные")
        form = QFormLayout(form_box)

        self.feed_combo = QComboBox()
        self.feed_combo.addItems(["Концентраты", "Сено", "Силос"])

        self.herd_spin = QSpinBox()
        self.herd_spin.setRange(1, 1_000_000)
        self.herd_spin.setValue(100)
        self.herd_spin.setSuffix(" гол.")

        self.days_spin = QSpinBox()
        self.days_spin.setRange(1, 366)
        self.days_spin.setValue(30)
        self.days_spin.setSuffix(" дн.")

        self.year_spin = QSpinBox()
        self.year_spin.setRange(2000, 2100)
        self.year_spin.setValue(date.today().year)

        form.addRow("Вид корма:", self.feed_combo)
        form.addRow("Поголовье коров:", self.herd_spin)
        form.addRow("Количество дней:", self.days_spin)
        form.addRow("Год:", self.year_spin)
        root.addWidget(form_box)

        mode_box = QGroupBox("Режим расчёта")
        mode_layout = QHBoxLayout(mode_box)
        self.planned_radio = QRadioButton("Плановый")
        self.actual_radio = QRadioButton("Фактический")
        self.planned_radio.setChecked(True)
        self.mode_group = QButtonGroup(self)
        self.mode_group.addButton(self.planned_radio)
        self.mode_group.addButton(self.actual_radio)
        mode_layout.addWidget(self.planned_radio)
        mode_layout.addWidget(self.actual_radio)
        root.addWidget(mode_box)

        self.calc_button = QPushButton("Рассчитать потребность")
        self.calc_button.clicked.connect(self.calculate)
        root.addWidget(self.calc_button)

        result_box = QGroupBox("Результаты расчёта")
        result_form = QFormLayout(result_box)

        self.norm_result = QDoubleSpinBox()
        self.norm_result.setReadOnly(True)
        self.norm_result.setButtonSymbols(QDoubleSpinBox.NoButtons)
        self.norm_result.setDecimals(2)
        self.norm_result.setSuffix(" ц/гол./день")

        self.need_result = QDoubleSpinBox()
        self.need_result.setReadOnly(True)
        self.need_result.setButtonSymbols(QDoubleSpinBox.NoButtons)
        self.need_result.setDecimals(2)
        self.need_result.setMaximum(1_000_000_000)
        self.need_result.setSuffix(" ц")

        result_form.addRow("Применённый норматив:", self.norm_result)
        result_form.addRow("Общая потребность:", self.need_result)
        root.addWidget(result_box)

        self.save_button = QPushButton("Сохранить в БД")
        self.save_button.setEnabled(False)
        self.save_button.clicked.connect(self.save)
        root.addWidget(self.save_button)
        root.addStretch()

    def calculate(self):
        feed = self.feed_combo.currentText()
        mode = "Фактический" if self.actual_radio.isChecked() else "Плановый"
        try:
            norm, need = calculate_need(
                feed, self.herd_spin.value(), self.days_spin.value(), mode
            )
        except ValueError as exc:
            QMessageBox.warning(self, "Ошибка ввода", str(exc))
            return

        self.calculated = {
            "feed_type": feed,
            "year": self.year_spin.value(),
            "herd_size": self.herd_spin.value(),
            "days": self.days_spin.value(),
            "norm": norm,
            "need": need,
            "calculation_mode": mode,
        }
        self.norm_result.setValue(norm)
        self.need_result.setValue(need)
        self.save_button.setEnabled(True)

    def save(self):
        if self.calculated is None:
            QMessageBox.warning(self, "Нет расчёта", "Сначала выполните расчёт.")
            return
        try:
            record_id = save_record(**self.calculated)
            QMessageBox.information(
                self, "Сохранено",
                f"Запись №{record_id} успешно сохранена в базу данных."
            )
            self.save_button.setEnabled(False)
        except Exception as exc:
            QMessageBox.critical(self, "Ошибка сохранения", str(exc))
