from .animal import Animal


class Goose(Animal):
    def __init__(self, name="Silly"):
        super().__init__(name, species="Goose")

    def sound(self):
        return "honk"

    def action(self):
        return "attacks anything and everything!"

def test_goose():
    assert goose.sound == "honk"
    assert goose.action == "attacks anything and everything!"
