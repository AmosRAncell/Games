from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from solitaire.Game import Game

def randomStrat(possibleMoves, rng, verbose=False):
    moveType = rng.choice(list(possibleMoves.keys()))
    if verbose:
        print(f'{moveType=}')
        print(possibleMoves[moveType])
    return rng.choice(possibleMoves[moveType])

def simpleStrat(moveTypePrefs):
    def recommendedMove(possibleMoves):
        for pref in moveTypePrefs:
            if len(possibleMoves[pref]) > 0:
                return possibleMoves[pref][0]
        return None
    return recommendedMove

# backtrack to see if Game is winnable from current state
# currently defined only for single player
def is_winnable(game: Game, verbose=True, depth=0) -> bool:
    if verbose: indent = "\t"*depth
    possibleMoves = game.players[0].possibleMoves(game.acePiles)
    if verbose:
        print(indent,'Possible Moves:')
        for moveType,moves in possibleMoves.items():
            print(indent,moveType)
            for move in moves:
                if moveType == 'p2p':
                    sourceToShow = move['source'].head()
                elif moveType == 'p2a':
                    sourceToShow = move['source'].tail()
                else :
                    sourceToShow = move['source']
                print(indent,'source',sourceToShow,'target',move['target'])
    if len(possibleMoves) == 0:
        if verbose:
            print(indent,f'Reached leaf, status: {game.numCardsMovedToAces=}')
        return game.numCardsMovedToAces == 52
    attempt = False
    for moveType, moves in possibleMoves.items():
        for move in moves:
            if verbose:
                # game.show()
                print(indent,"="*15)
                print(indent,f'Move Chosen: source {move["source"]}, target {move["target"]}')
            move['moverFunc'](move['source'],move['target'])
            attempt = attempt or is_winnable(game,verbose=verbose,depth=depth+1)
    return attempt