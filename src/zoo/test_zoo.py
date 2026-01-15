from zoo.elephant import Elephant
from zoo.kangaroo import Kangaroo
from zoo.rabbit import Rabbit


def test_elephant():
    assert Elephant().describe() == "Ellie the Elephant says toots and remembers everything!"


def test_kangaroo():
    assert Kangaroo().describe() == "Roo the Kangaroo says thumps and hops around happily."

def test_rabbit():
    assert Rabbit().describe() == "HoneyBoney the Rabbit says purr and is super fast n not lazy, will will from the tortoise, has learnt his lesson"
