import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
from PyQt5.QtCore import Qt
from database import init_db
from input_tab import InputTab
from chart_tab import ChartTab


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Расчёт потребности в кормах")
        self.resize(950, 650)

        tabs = QTabWidget()
        tabs.addTab(InputTab(), "Ввод данных")
        tabs.addTab(ChartTab(self), "Диаграмма")
        self.setCentralWidget(tabs)
        self.name_label = QLabel("Разработчик: Долгих Валерия Романовна")
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)


if __name__ == "__main__":
    init_db()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
