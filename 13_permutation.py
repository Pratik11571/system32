def solve_common_permutation():
    print("=== Common Permutation Finder ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    # The alphabet we will use to check frequencies in alphabetical order
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    while True:
        # 1. Input string A
        a = input("Enter the first string (a): ").strip()
        if a.lower() in ['exit', 'quit']:
            print("Exiting finder. Goodbye!")
            break

        # 2. Input string B
        b = input("Enter the second string (b): ").strip()
        if b.lower() in ['exit', 'quit']:
            print("Exiting finder. Goodbye!")
            break

        # Convert to lowercase just in case the user typed uppercase letters
        a = a.lower()
        b = b.lower()

        # 3. Frequency counting and comparison
        common_string = ""
        
        # Loop through a to z
        for char in alphabet:
            # Count how many times the character appears in both strings
            count_in_a = a.count(char)
            count_in_b = b.count(char)
            
            # The common amount is the minimum of the two counts
            common_count = min(count_in_a, count_in_b)
            
            # Add that character to our result 'common_count' times
            common_string += char * common_count

        # 4. Output the result
        if common_string:
            print(f"  -> 🏆 Longest Common Permutation: {common_string}\n")
        else:
            print("  -> ❌ No common characters found.\n")

if __name__ == "__main__":
    solve_common_permutation()