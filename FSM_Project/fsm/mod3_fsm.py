from .generic_fsm import generic_fsm

# Function for Modulo 3 FSM
def mod3_fsm():

    # --- Below are inputs for Modulo 3 FSM ---
    states = {0, 1, 2}
    input_alphabet = {0, 1}
    initial_state = 0
    accepted_states = {0, 1, 2}
    transitions = {
        (0, 0): 0,
        (0, 1): 1,
        (1, 0): 2,
        (1, 1): 0,
        (2, 0): 1,
        (2, 1): 2,
    }

    return generic_fsm(states, input_alphabet, transitions, initial_state, accepted_states)
