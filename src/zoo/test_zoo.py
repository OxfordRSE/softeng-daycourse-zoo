from zoo.elephant import Elephant
from zoo.kangaroo import Kangaroo
from zoo.goose import Goose

def test_elephant():
    assert Elephant().describe() == "Ellie the Elephant says toots and remembers everything!"


def test_kangaroo():
    assert Kangaroo().describe() == "Roo the Kangaroo says thumps and hops around happily."

def test_goose():
    assert Goose().describe() == "Silly the Goose says honk and attacks anything and everything!"