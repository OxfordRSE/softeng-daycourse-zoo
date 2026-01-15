from .animal import Animal


class PartyBoy(Animal):
    def __init__(self, name="Anis"):
        super().__init__(name, species="Party Boy")

    def sound(self):
        return "Hey ladies! Hey fellas!"

    def action(self):
        return "Lets have fun!!"