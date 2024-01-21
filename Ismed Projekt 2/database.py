import os
import sqlite3
from tkinter import messagebox

def create_connection(db_file):
    """Utwórz i zwróć połączenie z bazą danych."""
    conn = sqlite3.connect(db_file)
    return conn

def initialize_database(conn):
    """Inicjalizacja bazy danych."""
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS measurements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        glucose_level INTEGER NOT NULL
    );
    """)
    conn.commit()

def add_measurement_to_database(conn, date, time, level):
    """Dodaj pomiar do bazy danych."""
    cursor = conn.cursor()
    cursor.execute('INSERT INTO measurements (date, time, glucose_level) VALUES (?, ?, ?)', (date, time, level))
    conn.commit()

def get_measurements_from_database(conn):
    """Pobierz pomiary z bazy danych."""
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM measurements ORDER BY date DESC, time DESC')
    return cursor.fetchall()

def delete_measurement_from_database(conn, record_id):
    """Usuń pomiar z bazy danych."""
    cursor = conn.cursor()
    cursor.execute('DELETE FROM measurements WHERE id = ?', (record_id,))
    conn.commit()

def on_closing(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.conn.close()  # Zamknij połączenie z bazą danych
            if self.some_data_deleted:  # Sprawdź, czy dane zostały usunięte
                 os.remove(self.db_file)  # Usuń plik bazy danych
            self.destroy()