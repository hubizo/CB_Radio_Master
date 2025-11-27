from PySide6.QtWidgets import QMainWindow, QTabWidget
from PySide6.QtGui import QPalette, QColor

from cb_radio_master.tabs.morse_tab import MorseTab


# Główne okno aplikacji CB Radio Master
class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        # Ustawiamy tytuł okna i domyślny rozmiar
        self.setWindowTitle("CB Radio Master")
        self.resize(1000, 700)

        # Nakładamy ciemny, "radiowy" motyw kolorystyczny
        self._apply_dark_theme()

        # Tworzymy widget z zakładkami (każda zakładka to inny moduł aplikacji)
        self.tab_widget = QTabWidget(self)
        self.setCentralWidget(self.tab_widget)

        # Inicjalizujemy dostępne zakładki (na razie tylko Morse)
        self._init_tabs()

    # Ustawia ciemną paletę kolorów w stylu panelu radiowego
    def _apply_dark_theme(self) -> None:
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor(10, 10, 10))
        palette.setColor(QPalette.WindowText, QColor(0, 255, 0))
        palette.setColor(QPalette.Base, QColor(20, 20, 20))
        palette.setColor(QPalette.AlternateBase, QColor(30, 30, 30))
        palette.setColor(QPalette.ToolTipBase, QColor(255, 255, 220))
        palette.setColor(QPalette.ToolTipText, QColor(0, 0, 0))
        palette.setColor(QPalette.Text, QColor(0, 255, 0))
        palette.setColor(QPalette.Button, QColor(30, 30, 30))
        palette.setColor(QPalette.ButtonText, QColor(0, 255, 0))
        palette.setColor(QPalette.BrightText, QColor(255, 0, 0))
        palette.setColor(QPalette.Highlight, QColor(0, 120, 215))
        palette.setColor(QPalette.HighlightedText, QColor(0, 0, 0))
        self.setPalette(palette)

    # Tworzy i dodaje do okna poszczególne zakładki funkcjonalne
    def _init_tabs(self) -> None:
        # Zakładka z live dekoderem alfabetu Morse'a
        self.morse_tab = MorseTab(self)
        self.tab_widget.addTab(self.morse_tab, "Morse")

        # Kolejne zakładki (Satelita, Obrazek TX, Pasma) dodamy później
