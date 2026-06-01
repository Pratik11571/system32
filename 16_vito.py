def solve_vitos_family():
    print("=== Vito's Family (Minimum Distance Calculator) ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Ask the user for the street numbers
        user_input = input("Enter the relatives' street numbers separated by spaces (e.g., 2 4 6): ").strip()

        if user_input.lower() in ['exit', 'quit']:
            print("Exiting calculator. Goodbye!")
            break

        try:
            # Parse input into a list of integers
            streets = [int(x) for x in user_input.split()]

            if not streets:
                print("  -> Error: Please enter at least one street number.\n")
                continue

            # 2. Sort the array of streets from smallest to largest
            streets.sort()
            n = len(streets)

            # 3. Find the median element
            # If there's an even amount of relatives, either middle number works perfectly.
            # Integer division (//) naturally grabs the correct middle index.
            median = streets[n // 2]

            # 4. Calculate total distance from the median
            total_distance = sum(abs(street - median) for street in streets)

            # 5. Output Results
            print(f"\n  -> Relatives sorted: {streets}")
            print(f"  -> Optimal House Location (Median): {median}")
            print(f"  -> 🏆 MINIMUM TOTAL DISTANCE: {total_distance}\n")

        except ValueError:
            print("  -> Error: Please enter valid integer numbers only.\n")

if __name__ == '__main__':
    solve_vitos_family()