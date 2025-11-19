from wallet import Wallet


def test_add_money():
    w = Wallet("rouge", 150, 5, "Gucci")
    w.add_money(50)
    assert w.get_money() == 50


def test_add_card():
    w = Wallet("rouge", 150, 2, "Gucci")
    w.add_card()
    w.add_card()
    w.add_card()  # ne doit pas dépasser le portecarte
    assert w.cards == 2


def test_lost():
    w = Wallet("bleu", 120, 3, "Prada")
    w.add_money(100)
    w.add_card()
    w.lost()
    assert w.money == 0
    assert w.cards == 0
    assert w.lost_state is True
