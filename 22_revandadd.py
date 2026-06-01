def reverse_number(n):
    """Reverses the digits of an integer."""
    return int(str(n)[::-1])

def is_palindrome(n):
    """Checks if an integer is a palindrome."""
    return str(n) == str(n)[::-1]

def solve_reverse_and_add():
    print("=== Reverse and Add (Palindrome Generator) ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Ask for the starting number
        user_input = input("Enter a starting number (e.g., 195): ").strip()

        if user_input.lower() in ['exit', 'quit']:
            print("Exiting generator. Goodbye!")
            break

        try:
            num = int(user_input)
            if num < 0:
                print("  -> Error: Please enter a positive integer.\n")
                continue

            iterations = 0
            current_num = num

            print(f"\n--- Processing {num} ---")

            # 2. Check if it's already a palindrome before doing any math
            if is_palindrome(current_num):
                print(f"  -> {current_num} is already a palindrome! (0 iterations)\n")
                continue

            # 3. The Reverse and Add Loop
            while True:
                reversed_num = reverse_number(current_num)
                next_num = current_num + reversed_num
                iterations += 1

                # Show the math for this step
                print(f"  Step {iterations}: {current_num} + {reversed_num} = {next_num}")

                # 4. Check for success
                if is_palindrome(next_num):
                    print(f"\n  -> 🏆 RESULT: Found palindrome {next_num} in {iterations} iterations.\n")
                    break
                else:
                    # Setup the number for the next round
                    current_num = next_num

                # 5. Safety Break (Prevents infinite loops on Lychrel numbers like 196)
                if iterations >= 1000:
                    print(f"\n  -> 🛑 STOPPED: Reached 1000 iterations without finding a palindrome.")
                    print(f"     ({num} might be a Lychrel number!)\n")
                    break

        except ValueError:
            print("  -> Error: Please enter a valid integer.\n")

if __name__ == '__main__':
    solve_reverse_and_add()