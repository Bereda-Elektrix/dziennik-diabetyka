from gui import DziennikDiabetyka
from database import ZarzadzanieBazaDanych

if __name__ == "__main__":
    zarzadzanie_baza_danych = ZarzadzanieBazaDanych('dziennikdiabetyka.db')
    dziennik_diabetyka = DziennikDiabetyka(zarzadzanie_baza_danych)
    dziennik_diabetyka.mainloop()
