from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from solitaire.Card import Card
    from solitaire.Piles import AcePile

from solitaire.Deck import Deck
from solitaire.Piles import BoardPile
from solitaire.Strategy import simpleStrat
import numpy as np

class Player:
    
    def __init__(self, rng: np.random.Generator, strat=None) -> None:
        self.hand = Deck(rng)
        self.board = [BoardPile(self.hand.draw(i)) for i in range(1,8)]
        self.allKingsOut = sum([pile.tail().val == 13 for pile in self.board]) == 4
        if strat is None:
            self.strat = simpleStrat(['p2p','p2a','h2p','h2a'])
        else :
            self.strat = strat

    def show(self) -> None:
        for i,pile in enumerate(self.board):
            print(f'Pile {i}: {str(pile)}')
        print('---')
        print('Hand:',self.hand)

    def possibleMoves_pileToPile(self) -> list[dict]:
        moves = []
        for p1 in self.board:
            for p2 in self.board:
                if p1 == p2 or p1.empty():
                    continue
                if len(p1.hidden) == 0 and p2.empty():
                    continue # avoid infinite loop of moving piles back and forth between empty piles
                if p2.canAdd(p1.head(),self):
                    moves.append({'source':p1,'target':p2,'moverFunc':self.move_pileToPile})
        return moves

    def possibleMoves_handToPile(self) -> list[dict]:
        moves = []
        for card in self.hand[2::3]:
            for pile in self.board:
                if pile.canAdd(card,self):
                    moves.append({'source':card,'target':pile,'moverFunc':self.move_handToPile})
        return moves

    def possibleMoves_pileToAces(self,acePiles: list[AcePile]) -> list[dict]:
        print('-- insite possibleMoves_pileToAces ---')
        moves = []
        for pile in self.board:
            if pile.empty():
                continue
            for acePile in acePiles:
                print('\t',pile.tail(),"_" if acePile.empty() else acePile.tail())
                if acePile.canAdd(pile.tail()):
                    moves.append({'source':pile,'target':acePile,'moverFunc':self.move_pileToAces})
                    break # each card can be added to exactly one ace pile, so once you find one, you don't need to search the other ace piles. Technically, 1 can be added to any empty ace pile, but the results are identical so you can still just pick the first you find
        return moves

    def possibleMoves_handToAces(self,acePiles: list[AcePile]) -> list[dict]:
        moves = []
        for card in self.hand[2::3]:
            for acePile in acePiles:
                if acePile.canAdd(card):
                    moves.append({'source':card,'target':acePile,'moverFunc':self.move_handToAces})
                    break # each card can be added to exactly one ace pile, so once you find one, you don't need to search the other ace piles. Technically, 1 can be added to any empty ace pile, but the results are identical so you can still just pick the first you find
        return moves

    def possibleMoves(self,acePiles: list[AcePile]) -> dict[str,list[dict]]:
        return {
            'p2p':self.possibleMoves_pileToPile(),
            'h2p':self.possibleMoves_handToPile(),
            'p2a':self.possibleMoves_pileToAces(acePiles),
            'h2a':self.possibleMoves_handToAces(acePiles)
        }

    def showPossibleMoves(self,acePiles: list[AcePile]) -> None:
        print('Possible Moves:')
        for moveType,moves in self.possibleMoves(acePiles).items():
            print(moveType)
            for move in moves:
                if moveType == 'p2p':
                    sourceToShow = move['source'].head()
                elif moveType == 'p2a':
                    sourceToShow = move['source'].tail()
                else :
                    sourceToShow = move['source']
                print('source',sourceToShow,'target',move['target'])

    # assert: target.canAdd(source.head()) before running this!
    def move_pileToPile(self,source: BoardPile, target: BoardPile) -> None:
        while len(source.showing) > 0:
            target.add(source.showing.pop(0))
        if not source.empty():
            source.add(source.hidden.pop(0))

    # assert target.canAdd(source) before running this!
    def move_handToPile(self,source: Card,target: BoardPile) -> None:
        target.add(source)
        self.hand.cards.remove(source)

    # assert target.canAdd(source.showing.tail()) before running this!
    def move_pileToAces(self,source: BoardPile,target: AcePile) -> None:
        target.add(source.showing.pop())
        if len(source.showing) == 0 and len(source.hidden) != 0:
            source.add(source.hidden.pop(0))

    # assert target.canAdd(source) before running this!
    def move_handToAces(self,source: Card,target: AcePile) -> None:
        target.add(source)
        self.hand.cards.remove(source)