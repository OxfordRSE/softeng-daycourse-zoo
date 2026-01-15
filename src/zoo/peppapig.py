#peppapig.py
from .animal import Animal


class Peppapig(Animal):
    def __init__(self, name="Peppa"):
        super().__init__(name, species="Pig")

    def sound(self):
        return "I'm Peppa Pig!"

    def action(self):
        return "Oinkkkkkk"