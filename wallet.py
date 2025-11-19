class Wallet:
    def __init__(self, couleur: str, poids: float, portecarte: int, marque: str):
        self.couleur = couleur
        self.poids = poids
        self.portecarte = portecarte
        self.marque = marque
        self.money = 0
        self.cards = 0
        self.lost_state = False

    def get_money(self) -> int:
        return self.money

    def add_money(self, amount: int) -> None:
        if amount > 0:
            self.money += amount

    def check_money(self) -> str:
        return f"Solde : {self.money}€"

    def add_card(self) -> None:
        if self.cards < self.portecarte:
            self.cards += 1

    def lost(self) -> None:
        self.lost_state = True
        self.money = 0
        self.cards = 0
