# Solitaire Simulation
Solitaire rules engine, multiplayer runners, and simulation telemetry

Card: simple wrapper for a tuple (number 1-13, suit 'H','D','C','S')
    * val: int
    * suit: str

Deck: simple wrapper for a randomly ordered array of 52 cards
    * cards: list[Card]
    * draw(n): list[Card]. Mutable. Removes n cards from cards & returns them

Pile: two fields: 'showing': List of cards, 'hidden': List of cards
    * showing: List[Card]
    * hidden: List[Card]
    * head() -> showing[0]. The 'bottom' of the showing pile
    * tail() -> showing[-1]. The 'top' of the showing pile
    * canAdd(Card, *args) -> bool. Check if card can be added to pile
    * add(Card) -> None: move card to pile

Player: holds board (7 tableau piles), hand (remaining cards), & strategy. Functions to calculate possible moves & make them
    * board: List[BoardPile]. The 7 board piles
    * hand: Deck. The remaining cards
    * allKingsOut: bool. Whether or not all kings are out
    * possibleMoves(List[AcePile]) -> dict. Output dict w/ 4 keys: 'p2p','h2p','p2a','h2a', each with a list of possible moves
        of form {source: Card if coming from hand else pile, target: pile, moverFunc: moves source to target}

Game: holds multiple players & shared AcePiles. Then play walks through a game until it's done
    * nPlayers: int. Number of players
    * players: List[Player]
    * acePiles: List[AcePile]
    * finished: bool. Is game finished?
    * show() -> None: print each ace pile & player
    * play() -> None: play game. If verbose

Things to do:
* allKingsOut implementation --> should it be numKingsOut
* Make sure can use the same deck/start set up for different starts --> apples to apples comparisons of different strategies
* See how different the boards are using different strats: for 1 player solitaire, how much do the boards actually diverge. Or is there typically only one choice possible?
* How many solitaire games are there? --> accurate sample size needed
* Check earliest moment of all 4 kings
* Add type hinting
* Add avg number of cards played per player

Questions:
* What is the probability of wining 1 person solitaire? What is the best strategy?
* What features of the starting board & game are more/less strongly correlated with better scores (i.e., # of cards played)?
    * Sooner you get 4 kings the better
    * Higher avg values for starting board are better
    * More balance of different colors for starting board are better
    * Others? Could we cluster the starting boards & results for a bunch of games and infer?
* As number of players increases, is it true that avg cards played per person increases?
* With multiple players, is avg score better when players are roughly the same skill?