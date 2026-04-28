import randomizer

class GameState:
    def __init__(self):
        self.energy = 100
        self.reputation = 10
        self.inventory = []

def change_energy(state, amount):
    state.energy += amount
    if state.energy < 0:
        state.energy = 0

def change_reputation(state, amount):
    state.reputation += amount

def add_item(state, item):
    state.inventory.append(item)

def win_condition(state):
    return state.energy > 50 and state.reputation > 5

def lose_condition(state):
    return state.energy <= 0 or state.reputation <= 0