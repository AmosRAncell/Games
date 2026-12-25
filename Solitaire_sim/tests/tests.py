from solitaire import Card, Deck, BoardPile, AcePile, Player, Game
import numpy as np

# Test the Card class
def test_card():
    # Test valid card creation
    card = Card(5, 'H')
    assert card.val == 5
    assert card.suit == 'H'
    assert card.color == 'Red'
    assert str(card) == '5H'
    
    card = Card(13, 'S')
    assert card.val == 13
    assert card.suit == 'S'
    assert card.color == 'Black'
    assert str(card) == '13S'
    
    # Test invalid card creation
    try:
        Card(0, 'H')
    except ValueError:
        print("ValueError caught as expected for invalid value")
    
    try:
        Card(14, 'H')
    except ValueError:
        print("ValueError caught as expected for invalid value")
    
    try:
        Card(5, 'X')
    except ValueError:
        print("ValueError caught as expected for invalid suit")

# Test the Deck class
def test_deck():
    # Test deck initialization
    deck = Deck(np.random.default_rng(1))
    assert len(deck) == 52
    assert isinstance(deck.cards, list)
    
    # Test deck shuffle
    deck_str_before = str(deck)
    deck = Deck(np.random.default_rng(2))  # New deck should be shuffled again
    deck_str_after = str(deck)
    assert deck_str_before != deck_str_after  # Check that the decks are shuffled

    deck_also_seed_1 = Deck(np.random.default_rng(1))
    assert deck_str_before == str(deck_also_seed_1)  # Same seed should produce same shuffle

    deck = Deck(np.random.default_rng(1), cards=[Card(1,'H'), Card(1,'D'), Card(1,'C'), Card(1,'S'), Card(2,'H'), Card(2,'D'), Card(2,'C'), Card(2,'S'), Card(3,'H'), Card(3,'D'), Card(3,'C'), Card(3,'S'), Card(4,'H'), Card(4,'D'), Card(4,'C'), Card(4,'S'), Card(5,'H'), Card(5,'D'), Card(5,'C'), Card(5,'S'), Card(6,'H'), Card(6,'D'), Card(6,'C'), Card(6,'S'), Card(7,'H'), Card(7,'D'), Card(7,'C'), Card(7,'S'), Card(8,'H'), Card(8,'D'), Card(8,'C'), Card(8,'S'), Card(9,'H'), Card(9,'D'), Card(9,'C'), Card(9,'S'), Card(10,'H'), Card(10,'D'), Card(10,'C'), Card(10,'S'), Card(11,'H'), Card(11,'D'), Card(11,'C'), Card(11,'S'), Card(12,'H'), Card(12,'D'), Card(12,'C'), Card(12,'S'), Card(13,'H'), Card(13,'D'), Card(13,'C'), Card(13,'S')])
    drawn_cards = deck.draw(1)
    assert len(drawn_cards) == 1
    assert len(deck) == 51
    assert drawn_cards[0] == Card(1,'H')

    drawn_cards = deck.draw(5)
    assert len(drawn_cards) == 5
    assert len(deck) == 46
    assert drawn_cards[0] == Card(1,'D') and drawn_cards[1] == Card(1,'C') and drawn_cards[2] == Card(1,'S') and drawn_cards[3] == Card(2,'H') and drawn_cards[4] == Card(2,'D')

    drawn_cards = deck.draw(46)
    assert len(drawn_cards) == 46
    assert len(deck) == 0
    assert drawn_cards[-1] == Card(13,'S')

    # Test warning when trying to draw from empty deck
    drawn_cards = deck.draw(1)
    assert len(drawn_cards) == 0


def testBoardPileAdding():
    player = Player(rng=np.random.default_rng(1))
    while player.allKingsOut:
        player = Player(rng=np.random.default_rng())
    
    # Test standard add scenarios
    pile = BoardPile([Card(5,'H'),Card(4,'C'),Card(3,'D')])
    assert pile.canAdd(Card(4,'S'),player) == True
    assert pile.canAdd(Card(4,'H'),player) == False
    pile.add(Card(4,'S'))
    assert pile.canAdd(Card(3,'H'),player) == True
    assert pile.canAdd(Card(4,'S'),player) == False

    # Test adding to empty Board pile
    pile = BoardPile([])
    assert pile.canAdd(Card(13,'D'),player) == True
    assert pile.canAdd(Card(12,'D'),player) == False
    player.allKingsOut = True
    assert pile.canAdd(Card(12,'D'),player) == True

def testAcePileAdding():
    pile = AcePile([])
    assert pile.canAdd(Card(1,'H')) == True
    assert pile.canAdd(Card(2,'H')) == False
    pile.add(Card(1,'H'))
    assert pile.canAdd(Card(2,'H')) == True
    assert pile.canAdd(Card(2,'D')) == False
    pile.add(Card(2,'H'))
    assert pile.canAdd(Card(3,'H')) == True
    assert pile.canAdd(Card(3,'D')) == False
    pile = AcePile([Card(4,'C'),Card(3,'C')])
    assert pile.canAdd(Card(5,'C')) == True
    assert pile.canAdd(Card(5,'S')) == False
                                     

def testBoardPileAddingInteractive():
    d = Deck()
    print(d)
    print('---')
    
    p = BoardPile(d.cards[:5])
    print(p)
    
    while True:
        c = input('Card: ')
        val = c[:-1]
        suit = c[-1]
        if c == 'break':
            break
        try :
            val = int(val)
        except ValueError:
            print(f'enter a valid number! val = {val}')
        print(p.add(Card(val,suit)))
        print(p)
        print('-----')

def testAcePileAddingInteractive():
    p = AcePile()
    print(p)
    
    while True:
        c = input('Card: ')
        val = c[:-1]
        suit = c[-1]
        if c == 'break':
            break
        try :
            val = int(val)
        except ValueError:
            print(f'enter a valid number! val = {val}')
        print(p.add(Card(val,suit)))
        print(p)
        print('-----')


def testPossibleMoves():
    def showMoves(moves):
        print('Possible Moves:')
        for move in moves:
            print('card',move['card'],'target',move['target'])
    
    while True:
        x = input()
        if x != '':
            break
        g = Game(1)
        # g.acePiles[0].add(Card(1,'H'))
        # g.acePiles[1].add(Card(1,'D'))
        # g.acePiles[1].add(Card(2,'D'))
        # g.acePiles[2].add(Card(1,'C'))
        # g.acePiles[2].add(Card(2,'C'))
        # g.acePiles[2].add(Card(3,'C'))
        # g.acePiles[3].add(Card(1,'S'))
        g.show()    
        # showMoves(g.players[0].possibleMoves_pileToPile())
        # showMoves(g.players[0].possibleMoves_handToPile())
        # showMoves(g.players[0].possibleMoves_pileToAces(g.acePiles))
        # showMoves(g.players[0].possibleMoves_handToAces(g.acePiles))


print("Testing Card")
test_card()
print("All card tests passed.")
print('-'*20)

print("Testing Deck")
test_deck()
print("All deck tests passed.")
print('-'*20)

print("Testing BoardPile")
testBoardPileAdding()
print("All board pile tests passed.")
print('-'*20)

print("Testing AcePile")
testAcePileAdding()
print("All ace pile tests passed.")
print('-'*20)