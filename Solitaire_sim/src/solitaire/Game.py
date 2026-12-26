from solitaire.Player import Player
from solitaire.Piles import AcePile
import numpy as np

class Game:
    
    def __init__(self, nPlayers: int, rngs: list[np.random.Generator], strats: list) -> None:
        if nPlayers != 1:
            raise NotImplementedError('Game only implemented for 1 player')
        self.nPlayers = nPlayers
        assert len(rngs) == nPlayers, "Number of RNGs must match number of players"
        self.players = [Player(rng, strat) for rng, strat in zip(rngs, strats)]
        self.acePiles = [AcePile([]) for _ in range(4*self.nPlayers)]
        # metrics to track
        # metrics known now
        self.avgValAtStart = sum([pile.tail().val for pile in self.players[0].board])/7
        self.colorSpreadAtStart = sum([pile.tail().color == 'Red' for pile in self.players[0].board])/7
        # metrics to be tracked during game
        self.finished = False
        self.won = False
        self.numMovesMade = 0
        self.numMovesMadeWhenAllKingsOut = -1
        self.numCardsMovedToAces = 0
    
    def show(self) -> None:
        print('===== Aces =====')
        for acePile in self.acePiles:
            print(acePile,end=' ')
        print('\n')
        for i,player in enumerate(self.players):
            print(f'===== Player #{i} =====')
            player.show()
            print('\n')

    def play(self,verbose: bool = False) -> None:
        # For 1 player only!! Haven't figured out how want to implement multiple ppl yet
        if self.nPlayers != 1:
            raise NotImplementedError('Game.play() only implemented for 1 player')
        p = self.players[0]
        test = ''
        while test == '' and not self.finished:
            if verbose:
                test = input('')
                print(f'===== Moves Made: {self.numMovesMade} =====')
                self.show()
                p.showPossibleMoves(self.acePiles)
            move = p.strat(p.possibleMoves(self.acePiles))
            if move is None:
                self.finished = True
            else :
                if verbose:
                    print('Move Chosen:','source',move['source'],'target',move['target'])
                move['moverFunc'](move['source'],move['target'])
                self.numMovesMade += 1
                if p.allKingsOut and self.numMovesMadeWhenAllKingsOut == 0:
                    self.numMovesMadeWhenAllKingsOut = self.numMovesMade
                if isinstance(move['target'],AcePile):
                    self.numCardsMovedToAces += 1
            if verbose:
                print('\n\n Next Round \n\n')
        self.won = self.numMovesMade == 52
        return self.won, self.numMovesMade, self.numMovesMadeWhenAllKingsOut, self.numCardsMovedToAces