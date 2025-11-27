# CB Radio Master – instalacja i uruchamianie w wirtualnym środowisku (macOS)

Ten plik opisuje, jak na macOS stworzyć wirtualne środowisko Pythona, zainstalować zależności i uruchomić aplikację **CB Radio Master**.

## Wymagania wstępne

- Zainstalowany **Python 3** (sprawdź poleceniem):

```bash
python3 --version
```

Jeśli komenda `python3` nie działa, trzeba doinstalować Pythona (np. z python.org lub przez Homebrew).

## 1. Wejście do katalogu projektu

W terminalu przejdź do katalogu z projektem (tam, gdzie jest `main.py` i `requirements.txt`):

```bash
cd /Users/hub/Documents/GitHub/CB_Radio_Master
```

> Uwaga: jeśli projekt jest w innym katalogu na Twoim Macu, dostosuj ścieżkę.

## 2. Utworzenie wirtualnego środowiska (virtualenv)

Utwórz środowisko o nazwie `.venv` w katalogu projektu:

```bash
python3 -m venv .venv
```

Po tym kroku w katalogu projektu powstanie folder `.venv/` zawierający osobną instalację Pythona oraz pip.

## 3. Aktywacja wirtualnego środowiska

Aktywuj środowisko (ważne, aby instalacje szły do `.venv`, a nie globalnie):

```bash
source .venv/bin/activate
```

Po poprawnej aktywacji w terminalu na początku linii powinna pojawić się nazwa środowiska, np.:

```bash
(.venv) user@MacBook ...
```

Jeśli chcesz wyłączyć środowisko, w dowolnym momencie użyj:

```bash
deactivate
```

## 4. Aktualizacja pip (opcjonalnie, ale zalecane)

W aktywnym środowisku:

```bash
pip install --upgrade pip
```

## 5. Instalacja zależności z `requirements.txt`

Wciąż w aktywnym środowisku (`(.venv)` widoczne w terminalu):

```bash
pip install -r requirements.txt
```

To polecenie zainstaluje m.in.:

- PySide6 – bibliotekę do UI (Qt for Python),
- sounddevice – wejście/wyjście audio,
- numpy – obliczenia numeryczne.

## 6. Uruchomienie aplikacji

Po zainstalowaniu zależności możesz uruchomić aplikację komendą:

```bash
python main.py
```

Powinno otworzyć się okno **CB Radio Master** z zakładką **Morse**.

> Pamiętaj, aby przed uruchomieniem aplikacji mieć aktywne środowisko (`source .venv/bin/activate`).

## 7. Typowy workflow pracy nad projektem

1. Otwórz terminal.
2. Wejdź do katalogu projektu:

   ```bash
   cd /Users/hub/Documents/GitHub/CB_Radio_Master
   ```

3. Aktywuj wirtualne środowisko:

   ```bash
   source .venv/bin/activate
   ```

4. (Tylko po zmianach w `requirements.txt`) zainstaluj/aktualizuj paczki:

   ```bash
   pip install -r requirements.txt
   ```

5. Uruchom aplikację:

   ```bash
   python main.py
   ```

6. Po zakończeniu pracy możesz wyłączyć środowisko:

   ```bash
   deactivate
   ```

## 8. Rozwiązywanie typowych problemów

- **`python3: command not found`** – Python 3 nie jest dostępny w ścieżce. Zainstaluj Pythona i/lub sprawdź, czy `python3` wskazuje na poprawną wersję.
- **Błędy przy instalacji `PySide6`** – upewnij się, że masz aktualne `pip` i że używasz współczesnej wersji Pythona (minimum 3.8 zalecane).
- **Aplikacja nie startuje, import error np. `No module named 'cb_radio_master'`**:
  - sprawdź, czy uruchamiasz `python main.py` z katalogu, w którym leży `main.py`,
  - upewnij się, że w projekcie istnieje katalog `cb_radio_master` z plikiem `__init__.py`.

Jeśli pojawi się konkretny błąd przy instalacji lub uruchamianiu, skopiuj jego treść i możesz go wkleić do czatu – pomogę zdiagnozować problem.
