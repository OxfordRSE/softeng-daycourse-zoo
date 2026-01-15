#giraffe.py
from .animal import Animal


class Giraffe(Animal):
    def __init__(self, name="Gerald"):
        super().__init__(name, species="Giraffe")

    def sound(self):
        return "om nom nom"

    def action(self):
        return "Eats a leaf in a tall tree"
