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