
# crocodile.py

from .animal import Animal


class Crocodile(Animal):
    def __init__(self, name="Fin"):
        super().__init__(name, species="Crocodile")

    def sound(self):
        return "snaps"

    def action(self):
        return "is scary..."
