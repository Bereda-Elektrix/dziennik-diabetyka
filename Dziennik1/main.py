from dane import wczytaj_dane, zapisz_dane
from pacjent import Pacjent
from Pomiar import Pomiar
from pacjent import Pacjent
from Pomiar import Pomiar

def main():
    pacjenci, pomiary = wczytaj_dane()

    while True:
        print("\n--- Aplikacja Dietetyczna ---")
        print("1. Dodaj pacjenta")
        print("2. Dodaj pomiar")
        print("3. Zapisz i wyjdz")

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
