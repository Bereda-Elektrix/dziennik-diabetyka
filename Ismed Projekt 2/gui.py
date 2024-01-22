import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
from tkcalendar import DateEntry
class DziennikDiabetyka(tk.Tk):
    def __init__(self, zarzadzanie_baza_danych):
        super().__init__()
        self.title("Dziennik Diabetyka")
        self.zarzadzanie_baza_danych = zarzadzanie_baza_danych

        tk.Label(self, text="Data (RRRR-MM-DD):").pack()
        self.pole_data = DateEntry(self, date_pattern='y-mm-dd')
        self.pole_data.pack()

        tk.Label(self, text="Czas (GG:MM):").pack()
        self.pole_czas_button = tk.Button(self, text="Wybierz czas", command=self.open_time_picker)
        self.pole_czas_button.pack()
        self.pole_czas = tk.Entry(self)
        self.pole_czas.pack()

        tk.Label(self, text="Poziom glukozy (mg/dl):").pack()
        self.pole_poziom_glukozy = tk.Entry(self)
        self.pole_poziom_glukozy.pack()

        tk.Button(self, text="Dodaj Pomiar", command=self.dodaj_pomiar).pack()

        kolumny = ('ID', 'Data', 'Czas', 'Poziom Glukozy')
        self.tabela_pomiarow = ttk.Treeview(self, columns=kolumny, show='headings')
        for kol in kolumny:
            self.tabela_pomiarow.heading(kol, text=kol)
        self.tabela_pomiarow.pack()

        tk.Button(self, text="Generuj Wykres", command=self.generuj_wykres).pack()

        tk.Button(self, text="Usuń Wybrany Pomiar", command=self.usun_wybrany_pomiar).pack()

        self.aktualizuj_tabele()

    def open_time_picker(self):
        time_picker = tk.Toplevel(self)
        time_picker.title("Wybierz czas")

       
        tk.Label(time_picker, text="Godzina:").pack()
        self.hour_spinbox = tk.Spinbox(time_picker, from_=0, to=23, wrap=True, format="%02.0f")
        self.hour_spinbox.pack()

        
        tk.Label(time_picker, text="Minuty:").pack()
        self.minute_spinbox = tk.Spinbox(time_picker, from_=0, to=59, wrap=True, format="%02.0f")
        self.minute_spinbox.pack()

        
        ok_button = tk.Button(time_picker, text="OK", command=lambda: self.set_time(time_picker))
        ok_button.pack()

    def set_time(self, time_picker):
        time_str = f"{self.hour_spinbox.get()}:{self.minute_spinbox.get()}"
        self.pole_czas.delete(0, tk.END)
        self.pole_czas.insert(0, time_str)
        time_picker.destroy()
    def dodaj_pomiar(self):
        data = self.pole_data.get()
        czas = self.pole_czas.get()
        poziom_glukozy = self.pole_poziom_glukozy.get()
        if not (data and czas and poziom_glukozy.isdigit()):
            messagebox.showerror("Błąd", "Nieprawidłowe dane.")
            return

        poziom_glukozy = int(poziom_glukozy)
        status = self.klasyfikuj_poziom_glukozy(poziom_glukozy)
        messagebox.showinfo("Status Pomiaru", status)

        self.zarzadzanie_baza_danych.dodaj_pomiar_do_bazy(data, czas, poziom_glukozy)
        self.aktualizuj_tabele()
        self.pole_data.delete(0, tk.END)
        self.pole_czas.delete(0, tk.END)
        self.pole_poziom_glukozy.delete(0, tk.END)

    def usun_wybrany_pomiar(self):
        wybrane_elementy = self.tabela_pomiarow.selection()
        if not wybrane_elementy:
            messagebox.showerror("Błąd", "Nie wybrano żadnego elementu.")
            return

        for element in wybrane_elementy:
            id_rekordu = self.tabela_pomiarow.item(element)['values'][0]
            self.zarzadzanie_baza_danych.usun_pomiar_z_bazy(id_rekordu)
            self.tabela_pomiarow.delete(element)

        self.aktualizuj_tabele()

    def aktualizuj_tabele(self):
        for wiersz in self.tabela_pomiarow.get_children():
            self.tabela_pomiarow.delete(wiersz)
        for wiersz in self.zarzadzanie_baza_danych.pobierz_pomiary_z_bazy():
            self.tabela_pomiarow.insert('', 'end', values=wiersz)

    def generuj_wykres(self):
        dane = self.zarzadzanie_baza_danych.pobierz_pomiary_z_bazy()
        daty = []
        poziomy = []
        for wiersz in dane:
            try:
                data = datetime.strptime(wiersz[1], '%Y-%m-%d')
                daty.append(data)
                poziomy.append(wiersz[3])
            except ValueError as e:
                print(f"Błąd przy parsowaniu daty z wiersza {wiersz}: {e}")
                continue

        plt.figure('Wykres Poziomu Glukozy')
        plt.clf()
        plt.plot_date(daty, poziomy, 'b-')
        plt.xlabel('Data')
        plt.ylabel('Poziom Glukozy')
        plt.title('Poziom Glukozy w Czasie')
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        plt.gcf().autofmt_xdate()
        plt.show()

    def klasyfikuj_poziom_glukozy(self, poziom):
        poziom_mmol = poziom * 0.0555
        if poziom < 70:
            status = "Poziom glukozy poniżej normy!"
        elif 70 <= poziom <= 99:
            status = "Prawidłowy poziom glukozy."
        elif 100 <= poziom <= 125:
            status = "Stan przedcukrzycowy."
        elif poziom > 126:
            status = "Cukrzyca."
        else:
            status = "Nieznany status."
        return status
