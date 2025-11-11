from ..fsm.mod3_fsm import mod3_fsm

if __name__ == "__main__":
    mod3_fsm = mod3_fsm()

    # --- Example: binary inputs ---
    binary_inputs = ["0", "1", "10", "11", "101", "1101", "1001", "1010"]

    for binary_value in binary_inputs:
        # --- Converting binary input value to be ready for processing ---
        bits = [int(b) for b in binary_value]
        remainder = mod3_fsm.process_input(bits)
        print(f"Binary value: {binary_value} | Decimal value: {int(binary_value, 2)} | mod 3: {remainder}")

