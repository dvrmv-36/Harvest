ПРОЕКТ «РАСЧЁТ ПОТРЕБНОСТИ В КОРМАХ» — ВАРИАНТ 1

Структура:
harvest_project/
|-- main.py
|-- database.py
|-- calculations.py
|-- input_tab.py
|-- chart_tab.py
|-- requirements.txt
|-- README.txt
`-- tests/
    |-- conftest.py
    |-- test_calculations.py
    |-- test_database.py
    `-- test_events.py

Установка и запуск (Windows):
1. Установить Python 3.
2. Открыть терминал в папке harvest_project.
3. Установить библиотеки:
   python -m pip install -r requirements.txt
4. Запустить приложение:
   python main.py

База данных:
При первом запуске автоматически создаётся harvest.db и таблица records.
В таблице хранятся вид корма, год, поголовье, дни, норматив,
потребность и режим расчёта.

Тестирование:
В терминале выполнить:
   pytest tests/ -v
Ожидаемый результат: все тесты имеют статус PASSED.

Сборка EXE (выполнять в Windows):
   python -m pip install pyinstaller
   pyinstaller --onefile --windowed --name Harvest main.py

Готовый файл будет находиться в папке dist/Harvest.exe.
PyInstaller собирает приложение для той операционной системы, в которой
запущен. Поэтому Windows-файл Harvest.exe следует собирать в Windows.

Примечание по диаграмме:
Справочные значения — 51000 ц за позапрошлый год и 29500 ц за прошлый год
относительно года, выбранного в фильтре. Сохранённые расчёты отображаются
точками за выбранный год. Клик по точке расчёта выводит сведения о записи
в заголовок главного окна; при наведении на точку расчёта курсор меняется
на указатель-«руку».
