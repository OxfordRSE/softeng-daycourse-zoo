# morepork.py

from .animal import Animal


class Morepork(Animal):
    def __init__(self, name="Piggy"):
        super().__init__(name, species="Morepork")

    def sound(self):
        return "morepork"

    def action(self):
        return "annoys people at night"
