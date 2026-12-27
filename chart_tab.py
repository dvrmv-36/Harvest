from datetime import date
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QSpinBox,
    QPushButton
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QCursor
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import get_records


class ChartTab(QWidget):
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self._build_ui()
        self.canvas.mpl_connect("pick_event", self.on_pick)
        self.canvas.mpl_connect("motion_notify_event", self.on_motion)
        self.plot_chart()

    def _build_ui(self):
        root = QVBoxLayout(self)
        filters = QHBoxLayout()

        filters.addWidget(QLabel("Вид корма:"))
        self.feed_filter = QComboBox()
        self.feed_filter.addItems(
            ["Все виды кормов", "Концентраты", "Сено", "Силос"]
        )
        filters.addWidget(self.feed_filter)

        filters.addWidget(QLabel("Год:"))
        self.year_filter = QSpinBox()
        self.year_filter.setRange(2000, 2100)
        self.year_filter.setValue(date.today().year)
        filters.addWidget(self.year_filter)

        self.plot_button = QPushButton("График")
        self.plot_button.clicked.connect(self.plot_chart)
        filters.addWidget(self.plot_button)
        root.addLayout(filters)

        self.figure = Figure(figsize=(8, 5), tight_layout=True)
        self.canvas = FigureCanvas(self.figure)
        root.addWidget(self.canvas)

    def plot_chart(self):
        feed = self.feed_filter.currentText()
        year = self.year_filter.value()
        records = get_records(
            None if feed == "Все виды кормов" else feed, year
        )

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_title(f"Сравнение потребности в кормах: {feed.lower()}")
        ax.set_xlabel("Год")
        ax.set_ylabel("Потребность, ц")
        ax.grid(True, linestyle="--", alpha=0.45)

        historical_years = [year - 2, year - 1]
        historical_values = [51000, 29500]
        ax.scatter(
            historical_years, historical_values, color="gray",
            marker="s", s=85, label="Справочные значения", zorder=3
        )
        for x, y, label in zip(
            historical_years, historical_values,
            ["Позапрошлый год", "Прошлый год"]
        ):
            ax.annotate(label, (x, y), xytext=(6, 8),
                        textcoords="offset points", fontsize=8)

        if records:
            points = ax.scatter(
                [r.year for r in records],
                [r.need for r in records],
                color="tab:blue", marker="o", s=90,
                picker=8, label="Сохранённые расчёты", zorder=4
            )
            points.records = records
        else:
            ax.text(
                0.5, 0.92, "За выбранный год сохранённых расчётов нет",
                transform=ax.transAxes, ha="center", color="dimgray"
            )

        ax.set_xticks(sorted(set(historical_years + [year])))
        ax.legend(loc="best")
        self.canvas.draw()
        self.parent_window.setWindowTitle("Расчёт потребности в кормах")

    def on_pick(self, event):
        records = getattr(event.artist, "records", [])
        if not records or not len(event.ind):
            return
        record = records[int(event.ind[0])]
        self.parent_window.setWindowTitle(
            f"Запись №{record.id} | {record.feed_type} | {record.year} г. | "
            f"{record.need:.2f} ц | {record.calculation_mode}"
        )

    def on_motion(self, event):
        hand = False
        if event.inaxes:
            for artist in event.inaxes.collections:
                contains, _ = artist.contains(event)
                if contains and hasattr(artist, "records"):
                    hand = True
                    break
        self.canvas.setCursor(
            QCursor(Qt.PointingHandCursor if hand else Qt.ArrowCursor)
        )
