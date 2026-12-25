import numpy as np
from solitaire.Card import Card

class Deck:
    
    _rng = np.random.default_rng(1)
    
    def __init__(self) -> None:
        self.cards = [Card(val,suit) for val in range(1,14) for suit in 'HDCS']
        type(self)._rng.shuffle(self.cards)
    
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