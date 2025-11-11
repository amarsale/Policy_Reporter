import unittest
from ..fsm.mod3_fsm import mod3_fsm

class test_mod3_fsm(unittest.TestCase):
    # --- Tests for the Modulo 3 FSM ---

    def setUp(self):
        self.fsm = mod3_fsm()

    def test_all_transitions(self):
        # --- Ensure all transitions in mod 3 FSM are traversed ---
        bits1 = [1, 1, 0, 1]     # 1101 --> 13 -> remainder 1
        bits2 = [1, 0, 0, 1]     # 1001 --> 9 -> remainder 0
        bits3 = [1, 0, 1, 0]     # 1010 --> 10 -> remainder 1
        bits4 = [1, 0, 1, 1]     # 1010 --> 11 -> remainder 2

        rem1 = self.fsm.process_input(bits1)
        self.assertEqual(rem1, 1)

        rem2 = self.fsm.process_input(bits2)
        self.assertEqual(rem2, 0)

        rem3 = self.fsm.process_input(bits3)
        self.assertEqual(rem3, 1)

        rem4 = self.fsm.process_input(bits4)
        self.assertEqual(rem4, 2)

    def test_reset(self):
        # --- Ensure FSM resets correctly between separate runs ---
        bits1 = [1, 1, 0, 1]  # 1101 --> 13 -> remainder 1
        bits2 = [1, 0, 1]     # 101 --> 5 -> remainder 2

        rem1 = self.fsm.process_input(bits1)
        self.assertEqual(rem1, 1)

        rem2 = self.fsm.process_input(bits2)
        self.assertEqual(rem2, 2)

    def test_invalid_input_bit(self):
        # --- invalid input bit ---
        bits1 = [2, 1, 0, 1]  # 1101 --> 13 -> remainder 1

        with self.assertRaises(ValueError):
            self.fsm.process_input(bits1)

if __name__ == "__main__":
    unittest.main(verbosity=2) # --- Provide details about each test run and output ---
