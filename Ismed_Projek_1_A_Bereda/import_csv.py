import csv

class Pacjent:
    def __init__(self, id_pacjenta, imie, nazwisko):
        self.id_pacjenta = id_pacjenta
        self.imie = imie
        self.nazwisko = nazwisko

class Pomiar:
    def __init__(self, id_pacjenta, data, waga, wzrost):
        self.id_pacjenta = id_pacjenta
        self.data = data
        self.waga = waga
        self.wzrost = wzrost

def oblicz_bmi(waga, wzrost):
    return waga / (wzrost ** 2)

def zapisz_dane(pacjenci, pomiary, sciezka_pliku):
    with open(sciezka_pliku, 'w', newline='') as plik:
        pisarz = csv.writer(plik)
        pisarz.writerow(['ID Pacjenta', 'Imię', 'Nazwisko', 'Data Pomiaru', 'Waga', 'Wzrost', 'BMI'])

        for pacjent in pacjenci:
            pomiary_pacjenta = [m for m in pomiary if m.id_pacjenta == pacjent.id_pacjenta]
            for pomiar in pomiary_pacjenta:
                bmi = oblicz_bmi(pomiar.waga, pomiar.wzrost)
                pisarz.writerow([pacjent.id_pacjenta, pacjent.imie, pacjent.nazwisko, pomiar.data, pomiar.waga, pomiar.wzrost, f"{bmi:.2f}"])


def wczytaj_dane(nazwa_pliku="data.csv"):
    pacjenci = []
    pomiary = []
    with open(nazwa_pliku, 'r') as plik:
        czytelnik = csv.reader(plik)
        next(czytelnik)  # Pomija nagłówek
        for wiersz in czytelnik:
            if len(wiersz) == 6:
                id_pacjenta, imie, nazwisko, data, waga, wzrost = wiersz
                pacjenci.append(Pacjent(id_pacjenta, imie, nazwisko))
                pomiary.append(Pomiar(id_pacjenta, data, float(waga), float(wzrost)))
            else:
                print(f"Niepoprawny format danych w wierszu: {wiersz}")
    return pacjenci, pomiary

def main():
    pacjenci, pomiary = wczytaj_dane()

    while True:
        print("\n--- Aplikacja Dietetyczna ---")
        print("1. Dodaj pacjenta")
        print("2. Dodaj pomiar")
        print("3. Zapisz i wyjdź")

        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            id_pacjenta = input("Podaj ID pacjenta: ")
            imie = input("Podaj imię pacjenta: ")
            nazwisko = input("Podaj nazwisko pacjenta: ")
            pacjenci.append(Pacjent(id_pacjenta, imie, nazwisko))
            print("Dodano pacjenta.")

        elif wybor == "2":
            id_pacjenta = input("Podaj ID pacjenta dla pomiaru: ")
            data = input("Podaj datę pomiaru (RRRR-MM-DD): ")
            waga = float(input("Podaj wagę pacjenta (kg): "))
            wzrost = float(input("Podaj wzrost pacjenta (m): "))
            pomiary.append(Pomiar(id_pacjenta, data, waga, wzrost))
            print("Dodano pomiar.")

        elif wybor == "3":
            sciezka_pliku = input("Podaj ścieżkę do zapisu pliku :")
            zapisz_dane(pacjenci, pomiary, sciezka_pliku)
            print(f"Dane zapisane w {sciezka_pliku}. Kończenie pracy aplikacji.")
            break
if __name__ == "__main__":
    main()


