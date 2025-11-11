import unittest
from ..fsm.generic_fsm import generic_fsm

class test_generic_fsm(unittest.TestCase):
    # --- Tests for the generic FSM class ---

    def test_basic_fsm(self):
        # --- A simple FSM that switches state between 0 and 1 on input 0 ---
        states = {0, 1}
        input_alphabet = {0}
        transitions = {
            (0, 0): 1,
            (1, 0): 0
        }
        initial_state = 0
        accepted_states = {0, 1}
        fsm = generic_fsm(states, input_alphabet, transitions, initial_state, accepted_states)

        self.assertEqual(fsm.process_input([0]), 1)
        self.assertEqual(fsm.process_input([0, 0]), 0)

    def test_invalid_symbol_error(self):
        states = {0}
        input_alphabet = {0}
        transitions = {(0, 0): 0}
        initial_state = 0
        accepted_states = {0}
        fsm = generic_fsm(states, input_alphabet, transitions, initial_state, accepted_states)

        with self.assertRaises(ValueError):
            fsm.process_input([1])

    def test_missing_transition_error(self):
        states = {0}
        input_alphabet = {0, 1}
        transitions = {(0, 0): 0}  # Missing (0, 1)
        initial_state = 0
        accepted_states = {0}
        fsm = generic_fsm(states, input_alphabet, transitions, initial_state, accepted_states)

        with self.assertRaises(ValueError):
            fsm.process_input(['1'])

if __name__ == "__main__":
    unittest.main(verbosity=2) # --- Provide details about each test run and output ---
