class Card:
    
    def __init__(self, val: int, suit: str) -> None:
        if val < 1 or val > 13:
            print(f'value must be between 1 and 13 inclusive! You entered val = {val}')
            raise ValueError
        if suit not in 'HDCS':
            print(f'suit must be H (heart), D (diamond), C (club), or S (spade). You entered suit = {suit}')
            raise ValueError
        self.val = val
        self.suit = suit
        self.color = 'Black'
        if self.suit in 'HD':
            self.color = 'Red'
    
    def __str__(self) -> str:
        return f'{self.val}{self.suit}'

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.val == other.val and self.suit == other.suit