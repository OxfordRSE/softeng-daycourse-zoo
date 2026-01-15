#hippoptamus.py
from .animal import Animal


class Hippopotamus(Animal):
    def __init__(self, name="Hippie"):
        super().__init__(name, species="Hippopotamus")

    def sound(self):
        return "plonk"

    def action(self):
        return "splish splashes in pond."