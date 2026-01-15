# capibara.py

from .animal import Animal


class Capibara(Animal):
    def __init__(self, name="Carrot"):
        super().__init__(name, species="Capibara")

    def sound(self):
        return "CA-PI-BAAAAAARAAAHHHH"

    def action(self):
        return "brings happiness!"