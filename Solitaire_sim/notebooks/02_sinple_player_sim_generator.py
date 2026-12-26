from solitaire import *
import numpy as np
import pandas as pd
from datetime import datetime

# ----- User Input -----
NUM_SIMULATIONS = 1_000_000
BATCH_SIZE = NUM_SIMULATIONS // 100
EXISTING_SIM_DB_FILE = './Solitaire_sim/simulation_results/single_player_game_sims.csv'
# ----------------------

existing_sim_db = pd.read_csv(EXISTING_SIM_DB_FILE)
max_seed = existing_sim_db['seed'].max()

data = []
headers = [
    'seed',
    'avgValAtStart',
    'colorSpreadAtStart',
    'pileFirst_won',
    'pileFirst_numMoves',
    'pileFirst_numMovesWhenAllKingsOut',
    'pileFirst_numCardsMovedToAces',
    'aceFirst_won',
    'aceFirst_numMoves',
    'aceFirst_numMovesWhenAllKingsOut',
    'aceFirst_numCardsMovedToAces'
]
start = datetime.now()
print(f'Starting simulation at {start}. Running {NUM_SIMULATIONS} simulations with seeds {max_seed+1} to {max_seed+NUM_SIMULATIONS}')
for seed in range(max_seed+1, max_seed+1+NUM_SIMULATIONS):
    if seed - max_seed - 1 > 0 and (seed - max_seed - 1) % BATCH_SIZE == 0:
        print(f'Running simulation {seed-max_seed-1}/{NUM_SIMULATIONS} at {datetime.now()}')
        pd.DataFrame(data, columns=headers).to_csv(EXISTING_SIM_DB_FILE, index=False, mode='a', header=False)
        data = []
    print(seed)
    gamePileFirst = Game(1, [np.random.default_rng(seed)], [simpleStrat(['p2p','h2p','p2a','h2a'])])
    gameAceFirst = Game(1, [np.random.default_rng(seed)], [simpleStrat(['p2a','h2a','p2p','h2p'])])
    won1, numMoves1, numMovesWhenAllKingsOut1, numCardsMovedToAces1 = gamePileFirst.play(verbose=False)
    won2, numMoves2, numMovesWhenAllKingsOut2, numCardsMovedToAces2 = gameAceFirst.play(verbose=False)
    data.append([
        seed,
        gamePileFirst.avgValAtStart,
        gamePileFirst.colorSpreadAtStart,
        won1,
        numMoves1,
        numMovesWhenAllKingsOut1,
        numCardsMovedToAces1,
        won2,
        numMoves2,
        numMovesWhenAllKingsOut2,
        numCardsMovedToAces2
    ])

end = datetime.now()
print(f'Finished simulation at {end}. Total time: {end-start}')

if data != []:
    pd.DataFrame(data, columns=headers).to_csv(EXISTING_SIM_DB_FILE, index=False, mode='a', header=False)