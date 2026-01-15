from zoo.elephant import Elephant
from zoo.kangaroo import Kangaroo
from zoo.crocodile import Crocodile


def test_elephant():
    assert Elephant().describe() == "Ellie the Elephant says toots and remembers everything!"


def test_kangaroo():
    assert Kangaroo().describe() == "Roo the Kangaroo says thumps and hops around happily."

def test_crocodile():
    assert Crocodile().describe() == "Fin the Crocodile says snaps and is scary..."