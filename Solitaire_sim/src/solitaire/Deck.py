import numpy as np
from solitaire import Card

class Deck:
    
    _rng = np.random.default_rng(1)
    
    def __init__(self):
        self.cards = [Card(val,suit) for val in range(1,14) for suit in 'HDCS']
        type(self)._rng.shuffle(self.cards)
    
    def __str__(self):
        return str([str(card) for card in self.cards])

    def __len__(self):
        return len(self.cards)

    def __getitem__(self,index):
        return self.cards[index]
    
    def draw(self,n):
        if len(self) == 0:
            print('WARNING! Trying to draw from empty deck')
        drawn = self.cards[:n]
        self.cards = self.cards[n:]
        return drawn