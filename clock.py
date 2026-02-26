"""
Приложение "Цифровые часы" на PyQt5.
Отображает текущее время в формате ЧЧ:ММ:СС и изменяет размер шрифта при изменении размера окна.
"""


import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QIcon, QFont, QFontDatabase, QResizeEvent, QPalette, QColor


class DigitalClock(QWidget):
    """
    Виджет цифровых часов с автоматическим масштабированием шрифта.
    Класс создаёт окно с часами и динамически подстраивает размер текста под размеры окна.
    """

    __coefficient_for_window = 3
    __coefficient_for_font_w = 0.4
    __coefficient_for_font_h = 0.4

    def __init__(self):
        """
        Инициализирует окно цифровых часов.
        Определяет начальный размер и позицию окна, подготавливает таймер.
        """
        super().__init__()
        self.screen = QApplication.primaryScreen().availableGeometry()
        self.monitor_size = self.screen.size()
        self.window_width = self.monitor_size.width() // DigitalClock.__coefficient_for_window
        self.window_height = self.monitor_size.height() // DigitalClock.__coefficient_for_window
        self.set_start_position()
        self.font_size = min(
            self.window_width * DigitalClock.__coefficient_for_font_w,
            self.window_height * DigitalClock.__coefficient_for_font_h
        )
        self.setWindowTitle('Цифровые часы')
        self.setWindowIcon(QIcon('assets/clock_icon.png'))
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.main_logic()

    def main_logic(self) -> None:
        """
        Настраивает пользовательский интерфейс и таймер.
        Создаёт компоновку, применяет стили, загружает шрифт и запускает обновление времени.
        """
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)
        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet(
            'background-color: black;'
            'color: lime;'
        )

        font_id = QFontDatabase.addApplicationFont('assets/DS-DIGIB.TTF')
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        self.my_font = QFont(font_family, 50)
        self.my_font.setPixelSize(int(self.font_size))
        self.time_label.setFont(self.my_font)

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self) -> None:
        """
        Обновляет отображаемое время.
        """
        current_time = QTime.currentTime().toString('hh:mm:ss')
        self.time_label.setText(current_time)

    def update_font_size(self) -> None:
        """
        Пересчитывает размер шрифта при изменении размера окна.
        """
        self.font_size = min(
            self.size().width() * DigitalClock.__coefficient_for_font_w,
            self.size().height() * DigitalClock.__coefficient_for_font_h
        )
        self.my_font.setPixelSize(int(self.font_size))
        self.time_label.setFont(self.my_font)

    def set_start_position(self) -> None:
        """
        Устанавливает начальную позицию появления окна (в центре).
        """
        x_start = (self.monitor_size.width() - self.window_width) // 2
        y_start = (self.monitor_size.height() - self.window_height) // 2
        self.setGeometry(x_start, y_start, self.window_width, self.window_height)

    def resizeEvent(self, event: QResizeEvent) -> None:
        """
        Обрабатывает событие изменения размеров окна.
        При каждом изменении размеров окна вызывает функцию для пересчёта размера шрифта.

        Args:
            event (QResizeEvent): Событие изменения размера окна.
        """
        self.update_font_size()
        super().resizeEvent(event)


def main():
    """
    Точка входа в приложение.
    Создаёт объект QApplication и DigitalClock. Запускает главный цикл обработки событий.
    """
    app = QApplication(sys.argv)
    dark_frame = QPalette()
    dark_frame.setColor(QPalette.Window, QColor(0, 0, 0))
    app.setPalette(dark_frame)
    window = DigitalClock()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()