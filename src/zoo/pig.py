from animal import Animal

class Pig(Animal):
    def __init__(self, name = "Hog"):
        super().__init__(name, species = "Porcine")

    def sound(self):
        return "oink"

    def action(self):
        return "eats all day greedily"
