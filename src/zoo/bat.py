#bat.py
from .animal import Animal


class Bat(Animal):
    def __init__(self, name="Barry"):
        super().__init__(name, species="Bat")

    def sound(self):
        return "swooooosh"

    def action(self):
        return "Flutters away into the night"
