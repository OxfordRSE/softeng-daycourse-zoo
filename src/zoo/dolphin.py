# dolphin.py

from .animal import Animal


class Dolphin(Animal):
    def __init__(self, name="Fred"):
        super().__init__(name, species="Dolphin")

    def sound(self):
        return "click"

    def action(self):
        return "jumps in water"