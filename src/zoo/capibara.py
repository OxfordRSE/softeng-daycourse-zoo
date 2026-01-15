# capibara.py

from .animal import Animal


class Capibara(Animal):
    def __init__(self, name="Carrot"):
        super().__init__(name, species="Capibara")

    def sound(self):
        return "CA-PI-BAAAAAARAAAHHHH"

    def action(self):
        return "brings happiness!"


def test_capibara():
    carrot = Capibara()
    assert type(carrot.sound()) == str
    assert type(carrot.action()) == str