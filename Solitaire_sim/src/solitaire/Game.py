from solitaire.Player import Player
from solitaire.Piles import AcePile

class Game:
    
    def __init__(self, nPlayers: int) -> None:
        self.nPlayers = nPlayers
        self.players = [Player() for _ in range(self.nPlayers)]
        self.acePiles = [AcePile([]) for _ in range(4*self.nPlayers)]
        self.finished = False
    
    def show(self) -> None:
        print('===== Aces =====')
        for acePile in self.acePiles:
            print(acePile,end=' ')
        print('\n')
        for i,player in enumerate(self.players):
            print(f'===== Player #{i} =====')
            player.show()
            print('\n')

    def play(self) -> None:
        # For 1 player only!! Haven't figured out how want to implement multiple ppl yet
        if self.nPlayers != 1:
            raise NotImplementedError('Game.play() only implemented for 1 player')
        p = self.players[0]
        test = ''
        while test == '' and not self.finished:
            test = input('')
            self.show()
            p.showPossibleMoves(self.acePiles)
            move = p.strat(p.possibleMoves(self.acePiles))
            # NOTE: Idea: could have possibleMoves_* return also a moverFunc which tells how to execute the move
            if move is None:
                self.finished = False
            else :
                print('Move Chosen:','source',move['source'],'target',move['target'])
                move['moverFunc'](move['source'],move['target'])
            print('\n\n Next Round \n\n')