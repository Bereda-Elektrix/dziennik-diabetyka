import sqlite3

class ZarzadzanieBazaDanych:

    def __init__(self, nazwa_pliku_db):
        self.polaczenie = self.utworz_polaczenie(nazwa_pliku_db)
        self.zainicjalizuj_baze_danych()

    def utworz_polaczenie(self, nazwa_pliku_db):
        polaczenie = sqlite3.connect(nazwa_pliku_db)
        return polaczenie

    def zainicjalizuj_baze_danych(self):
        kursor = self.polaczenie.cursor()
        kursor.execute("""
        CREATE TABLE IF NOT EXISTS pomiary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            czas TEXT NOT NULL,
            poziom_glukozy INTEGER NOT NULL
        );
        """)
        self.polaczenie.commit()

    def dodaj_pomiar_do_bazy(self, data, czas, poziom_glukozy):
        kursor = self.polaczenie.cursor()
        kursor.execute('INSERT INTO pomiary (data, czas, poziom_glukozy) VALUES (?, ?, ?)', (data, czas, poziom_glukozy))
        self.polaczenie.commit()

    def pobierz_pomiary_z_bazy(self):
        kursor = self.polaczenie.cursor()
        kursor.execute('SELECT * FROM pomiary ORDER BY data DESC, czas DESC')
        return kursor.fetchall()

    def usun_pomiar_z_bazy(self, id_rekordu):
        kursor = self.polaczenie.cursor()
        kursor.execute('DELETE FROM pomiary WHERE id = ?', (id_rekordu,))
        self.polaczenie.commit()
