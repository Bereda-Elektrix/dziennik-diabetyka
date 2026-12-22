# Dziennik diabetyka

Aplikacja okienkowa w Pythonie do zapisywania pomiarów glukozy. Dane trafiają do lokalnej bazy SQLite, a aplikacja pokazuje je w tabeli i na wykresie.

## Funkcje (`Dziennik2`)

- dodawanie pomiaru z datą, godziną i poziomem glukozy w mg/dl
- informacja, w jakim zakresie mieści się wynik
- lista pomiarów z możliwością usuwania
- wykres poziomu glukozy w czasie

**Technologie:** Python, Tkinter, SQLite, Matplotlib

## Uruchomienie

```bash
pip install -r requirements.txt
cd Dziennik2
python main.py
```

Plik bazy tworzy się sam przy pierwszym uruchomieniu.

## Budowa

| Plik | Rola |
|---|---|
| `Dziennik2/gui.py` | okno, formularz, tabela i wykres |
| `Dziennik2/database.py` | zapis i odczyt z SQLite |
| `Dziennik1/` | wcześniejsze ćwiczenie: konsolowy rejestr pacjentów z BMI i zapisem do CSV |

Projekt studencki z Politechniki Warszawskiej. Klasyfikacja wyników jest uproszczona i nie służy do diagnozowania.
