
# --- Generic FSM Class ---
class generic_fsm:
   
    #================= Input Parameters Info =================
    # --- total_states: finite set of states (Q)
    # --- input: input alphabet (Σ)
    # --- transitions: transition function (δ:Q×Σ→Q)
    # --- initial_state: initial state (q0)
    # --- accepted_states: set of accepting/final states (F ⊆ Q)
    #==========================================================

    def __init__(self, total_states, input_alphabet, transitions, initial_state, accepted_states):
        self.total_states = total_states
        self.input_alphabet = input_alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.accepted_states = accepted_states
        self.current_state = initial_state

    def reset_state(self):
        # --- Reset to the initial state ---
        self.current_state = self.initial_state

    def process_bit(self, bit):
        # --- Process a single input bit ---
        if bit not in self.input_alphabet:
            raise ValueError(f"Invalid bit")
        key = (self.current_state, bit)
        if key not in self.transitions:
            raise ValueError(f"No transition defined")
        self.current_state = self.transitions[key]

    def process_input(self, input_sequence):
        # --- Process a set of input bits and return the final state ---
        self.reset_state()
        for bit in input_sequence:
            self.process_bit(bit)
        return self.current_state

    def is_accepting(self):
        # --- Return True if current state is an accepting state ---
        return self.current_state in self.accepted_states


