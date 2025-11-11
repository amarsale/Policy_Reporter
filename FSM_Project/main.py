from fsm.mod3_fsm import mod3_fsm

if __name__ == "__main__":
    mod3_fsm = mod3_fsm()

    # --- Waiting for binary input from user ---
    binary_input = input("Enter a binary number: ").strip()

    if not all(bit in "01" for bit in binary_input):
        print("Invalid input. Please enter input as 0s and 1s only.")
    else:
        bits = [int(b) for b in binary_input]
        remainder = mod3_fsm.process_input(bits)
        print(f"The remainder when {binary_input} (Decimal: {int(binary_input, 2)}) is divided by 3 is: {remainder}")

    

