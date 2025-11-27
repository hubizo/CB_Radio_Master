from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QHBoxLayout, QComboBox
from PySide6.QtCore import Qt


# Zakładka odpowiedzialna za live dekodowanie alfabetu Morse'a z sygnału audio
class MorseTab(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._build_ui()

    # Buduje interfejs użytkownika dla zakładki
    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)

        # Nagłówek zakładki
        title = QLabel("Live dekoder alfabetu Morse'a")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        # Górny pasek z wyborem urządzenia audio i przyciskami Start/Stop
        controls_layout = QHBoxLayout()

        # Lista dostępnych urządzeń wejściowych (mikrofon, karta dźwiękowa z CB/Baofenga itd.)
        self.device_combo = QComboBox()
        self.device_combo.addItem("Domyślne urządzenie audio")
        controls_layout.addWidget(QLabel("Wejście audio:"))
        controls_layout.addWidget(self.device_combo)

        # Przyciski do uruchamiania i zatrzymywania nasłuchu/dekodowania
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.stop_button.setEnabled(False)

        controls_layout.addWidget(self.start_button)
        controls_layout.addWidget(self.stop_button)

        layout.addLayout(controls_layout)

        # Pole tekstowe, w którym będzie pojawiać się zdekodowany tekst Morse'a
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("Tutaj pojawi się zdekodowany tekst Morse'a...")
        layout.addWidget(self.output_text)

        self.setLayout(layout)

        # Logika audio/dekodera zostanie dodana w kolejnym kroku
