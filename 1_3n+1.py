def cycle_length(n):
    """Calculates the Collatz cycle length for a given number."""
    count = 1
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    return count

def main():
    print("=== Collatz Conjecture (3n + 1) Max Cycle Calculator ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Provide clear input instructions
        user_input = input("Enter a pair of numbers (e.g., '1 10'): ").strip()
        
        # Check if the user wants to exit
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting calculator. Goodbye!")
            break
            
        parts = user_input.split()
        
        # Ensure they typed exactly two things
        if len(parts) != 2:
            print("  -> Error: You must enter exactly two numbers separated by a space.\n")
            continue
            
        try:
            i = int(parts[0])
            j = int(parts[1])
            
            if i <= 0 or j <= 0:
                print("  -> Error: Please enter strictly positive integers (greater than 0).\n")
                continue
            
            # Ensure we iterate from the smaller to the larger number
            start = min(i, j)
            end = max(i, j)
            
            max_cycle = 0
            
            # Calculate the max cycle length for the range
            for num in range(start, end + 1):
                length = cycle_length(num)
                if length > max_cycle:
                    max_cycle = length
                    
            # Print the exact original inputs alongside the result
            print(f"  -> Result: {i} {j} {max_cycle}\n")
            
        except ValueError:
            print("  -> Error: Please enter valid integer numbers only.\n")

if __name__ == "__main__":
    main()