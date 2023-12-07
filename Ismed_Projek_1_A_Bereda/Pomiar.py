class Pomiar:
    def __init__(self, id_pacjenta, data, waga, wzrost):
        self.id_pacjenta = id_pacjenta
        self.data = data
        self.waga = waga
        self.wzrost = wzrost

    def oblicz_bmi(self):
        return self.waga / (self.wzrost ** 2)
