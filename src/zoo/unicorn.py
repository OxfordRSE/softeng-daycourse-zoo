#unicorn.py
from .animal import Animal


class Unicorn(Animal):
    def __init__(self, name="Sparkle"):
        super().__init__(name, species="Unicorn")

    def sound(self):
        return "Slayyyyyyy"

    def action(self):
        return "Vomits ranibows"
