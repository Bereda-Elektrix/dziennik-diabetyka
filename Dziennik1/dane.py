import csv
from Pomiar import Pomiar
from pacjent import Pacjent

def zapisz_dane(pacjenci, pomiary, sciezka_pliku):
    with open(sciezka_pliku, 'w', newline='', encoding='utf-8') as plik:
        pisarz = csv.writer(plik)
        pisarz.writerow(['ID Pacjenta', 'Imie', 'Nazwisko', 'Data Pomiaru', 'Waga', 'Wzrost', 'BMI'])

        for pacjent in pacjenci:
            pomiary_pacjenta = [m for m in pomiary if m.id_pacjenta == pacjent.id_pacjenta]
            for pomiar in pomiary_pacjenta:
                bmi = pomiar.oblicz_bmi()
                pisarz.writerow([pacjent.id_pacjenta, pacjent.imie, pacjent.nazwisko, pomiar.data, pomiar.waga, pomiar.wzrost, f"{bmi:.2f}"])

def wczytaj_dane(nazwa_pliku="data.csv"):
    pacjenci = []
    pomiary = []
    with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
        czytelnik = csv.reader(plik)
        next(czytelnik)  # Skip header
        for wiersz in czytelnik:
            if len(wiersz) == 7:
                # BMI z pliku pomijamy, bo jest liczone z wagi i wzrostu
                id_pacjenta, imie, nazwisko, data, waga, wzrost, _ = wiersz
                if all(p.id_pacjenta != id_pacjenta for p in pacjenci):
                    pacjenci.append(Pacjent(id_pacjenta, imie, nazwisko))
                pomiary.append(Pomiar(id_pacjenta, data, float(waga), float(wzrost)))
            else:
                print(f"Niepoprawny format danych w wierszu: {wiersz}")
    return pacjenci, pomiary
