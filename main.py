from PySide6.QtWidgets import QApplication
from cb_radio_master.main_window import MainWindow
import sys


# Główna funkcja uruchamiająca aplikację Qt
def main():
    # Tworzymy obiekt aplikacji Qt i przekazujemy argumenty z linii komend
    app = QApplication(sys.argv)

    # Tworzymy i pokazujemy główne okno aplikacji
    window = MainWindow()
    window.show()

    # Uruchamiamy główną pętlę zdarzeń Qt i kończymy program po jej zamknięciu
    sys.exit(app.exec())


# Dzięki temu plik może być zarówno importowany, jak i uruchamiany bezpośrednio
if __name__ == "__main__":
    main()
