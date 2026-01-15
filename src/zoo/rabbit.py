
#rabbit.py

from .animal import Animal


class Rabbit(Animal):
    def __init__(self, name="HoneyBoney"):
        super().__init__(name, species="Rabbit")

    def sound(self):
        return "purr"

    def action(self):
        return "is super fast n not lazy, will win from the tortoise, has learnt his lesson"

    
