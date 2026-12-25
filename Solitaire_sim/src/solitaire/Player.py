from solitaire import Card, Deck, Pile, BoardPile, simpleStrat


class Player:
    
    def __init__(self,strat=None) -> None:
        self.hand = Deck()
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
                if p1 == p2:
                    continue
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

    def possibleMoves_pileToAces(self,acePiles: list[Pile]) -> list[dict]:
        moves = []
        for pile in self.board:
            for acePile in acePiles:
                if acePile.canAdd(pile.tail()):
                    moves.append({'source':pile,'target':acePile,'moverFunc':self.move_pileToAces})
        return moves

    def possibleMoves_handToAces(self,acePiles: list[Pile]) -> list[dict]:
        moves = []
        for card in self.hand[2::3]:
            for acePile in acePiles:
                if acePile.canAdd(card):
                    moves.append({'source':card,'target':acePile,'moverFunc':self.move_handToAces})
        return moves

    def possibleMoves(self,acePiles: list[Pile]) -> dict[str,list[dict]]:
        return {
            'p2p':self.possibleMoves_pileToPile(),
            'h2p':self.possibleMoves_handToPile(),
            'p2a':self.possibleMoves_pileToAces(acePiles),
            'h2a':self.possibleMoves_handToAces(acePiles)
        }

    def showPossibleMoves(self,acePiles: list[Pile]) -> None:
        print('Possible Moves:')
        for moveType,moves in self.possibleMoves(acePiles).items():
            print(moveType)
            for move in moves:
                sourceToShow = move['source'].head() if isinstance(move['source'],Pile) else move['source'] 
                print('source',sourceToShow,'target',move['target'])

    # assert: target.canAdd(source.head()) before running this!
    def move_pileToPile(self,source: Pile,target: Pile) -> None:
        while len(source.showing) > 0:
            target.add(source.showing.pop(0))
        if not source.empty():
            source.add(source.hidden.pop(0))

    # assert target.canAdd(source) before running this!
    def move_handToPile(self,source: Card,target: Pile) -> None:
        target.add(source)
        self.hand.remove(source)

    # assert target.canAdd(source.showing.head()) before running this!
    def move_pileToAces(self,source: Pile,target: Pile) -> None:
        target.add(source.showing.pop(0))
        if len(source.showing) == 0 and len(source.hidden) != 0:
            source.add(source.hidden.pop(0))

    # assert target.canAdd(source) before running this!
    def move_handToAces(self,source: Card,target: Pile) -> None:
        target.add(source)
        self.hand.remove(source)