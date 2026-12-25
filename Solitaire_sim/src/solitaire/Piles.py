from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from solitaire.Card import Card
    from solitaire.Player import Player

class Pile:
    
    def __init__(self, cards: list[Card]) -> None:
        self.showing = [cards[0]] if len(cards) > 0 else []
        self.hidden = cards[1:]
    
    def __str__(self) -> str:
        return ' '.join(map(str,self.showing)) + ' || ' + ' '.join(map(str,self.hidden))

    def head(self) -> Card:
        return self.showing[0]

    def tail(self) -> Card:
        return self.showing[-1]

    def empty(self) -> bool:
        return len(self.showing) == 0 and len(self.hidden) == 0

    def canAdd(self,card: Card) -> bool:
        raise NotImplemented

    def add(self,card: Card) -> None:
        raise NotImplemented


class BoardPile(Pile):

    def __init__(self,cards: list[Card]) -> None:
        super().__init__(cards)
    
    def canAdd(self,card: Card,player: Player) -> bool:
        if self.empty():
            return card.val == 13 or player.allKingsOut
        return card.val == self.tail().val-1 and card.color != self.tail().color

    def add(self,card: Card) -> None:
        self.showing.append(card)

class AcePile(Pile):

    def __init__(self,cards: list[Card]) -> None:
        super().__init__(cards)
    
    def __str__(self) -> str:
        if len(self.showing) == 0:
            return '_'
        return str(self.tail())
    
    def canAdd(self,card: Card) -> bool:
        if len(self.showing) == 0:
            return card.val == 1
        return card.val == self.tail().val + 1 and card.suit == self.tail().suit

    # Assert: len(self.showing) should always be 0 or 1
    def add(self,card: Card) -> None:
        if len(self.showing) > 0:
            self.hidden.append(self.showing.pop())
        self.showing.append(card)
