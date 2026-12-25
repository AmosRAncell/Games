import numpy as np
from solitaire.Card import Card

class Deck:
    
    def __init__(self, rng: np.random.Generator, cards: list[Card] = None) -> None:
        self.rng = rng
        if cards is None:
            self.cards = [Card(val,suit) for val in range(1,14) for suit in 'HDCS']
            self.rng.shuffle(self.cards)
        else:
            assert len(cards) == 52, "Custom cards must be a full deck of 52 cards"
            self.cards = cards
            print('WARNING! Deck initialized with custom cards, not shuffled')
    
    def __str__(self) -> str:
        return str([str(card) for card in self.cards])

    def __len__(self) -> int:
        return len(self.cards)

    def __getitem__(self,index: int) -> Card:
        return self.cards[index]
    
    def draw(self,n: int) -> list[Card]:
        if len(self) == 0:
            print('WARNING! Trying to draw from empty deck')
        drawn = self.cards[:n]
        self.cards = self.cards[n:]
        return drawn