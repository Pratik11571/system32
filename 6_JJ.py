def solve_jolly_jumpers_split():
    print("=== Jolly Jumper Checker ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Ask for N individually
        n_input = input("Enter the number of elements (N): ").strip()
        
        if n_input.lower() in ['exit', 'quit']:
            print("Exiting Jolly Jumper Checker. Goodbye!")
            break
            
        try:
            n = int(n_input)
            if n <= 0:
                print("  -> Error: N must be greater than 0.\n")
                continue
        except ValueError:
            print("  -> Error: Please enter a valid integer for N.\n")
            continue

        # 2. Ask for the sequence individually
        seq_input = input(f"Enter the {n} numbers separated by spaces: ").strip()
        
        if seq_input.lower() in ['exit', 'quit']:
            print("Exiting Jolly Jumper Checker. Goodbye!")
            break

        parts = seq_input.split()
        
        try:
            sequence = [int(x) for x in parts]
            
            # Validate that the sequence length matches N
            if len(sequence) != n:
                print(f"  -> Error: You entered {len(sequence)} numbers, but N is {n}. Try again.\n")
                continue

            # Rule check: A sequence of length 1 is automatically Jolly
            if n == 1:
                print("  -> Result: ✅ Jolly (A sequence of 1 is always Jolly)\n")
                continue

            # 3. Calculate absolute differences
            seen_diffs = set()
            is_jolly = True

            for i in range(1, n):
                diff = abs(sequence[i] - sequence[i-1])

                # Check if the difference is valid (between 1 and n-1, and unique)
                if diff < 1 or diff > n - 1 or diff in seen_diffs:
                    is_jolly = False
                    break

                seen_diffs.add(diff)

            # 4. Output the result
            if is_jolly:
                print("  -> Result: ✅ Jolly\n")
            else:
                print("  -> Result: ❌ Not Jolly\n")

        except ValueError:
            print("  -> Error: Please enter valid numbers only.\n")

if __name__ == "__main__":
    solve_jolly_jumpers_split()