def setup_deck(n):
    """Initializes a deck of N cards (Maximum 52)."""
    suits = ["Clubs", "Diamonds", "Hearts", "Spades"]
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append(f"{rank} of {suit}")
            if len(deck) == n:
                return deck
    return deck

def solve_stack_em_up_flexible():
    print("=== Stack 'em Up: Flexible Shuffling ===\n")
    
    try:
        # 1. Ask for the Deck Size
        n = int(input("Enter deck size (e.g., 52): ").strip())
        if n < 1 or n > 52:
            print("\nError: Deck size must be between 1 and 52.")
            return
            
        deck = setup_deck(n)
        print(f"\n[Generated a deck of {n} cards.]")
        
        # 2. Get the shuffle rules
        shuffle_count = int(input("\nEnter number of defined shuffles: ").strip())
        permutations = []
        
        for i in range(shuffle_count):
            print(f"\nEnter the numbers for Shuffle #{i + 1} (separated by spaces).")
            print(f"Note: You can enter anywhere from 1 to {n} numbers. Unmentioned cards will stay in order.")
            
            line = input(f"Your numbers: ").strip().split()
            
            # Convert human input to 0-based Python indices
            user_perm = []
            for x in line:
                val = int(x) - 1
                if val < 0 or val >= n:
                    print(f"Error: Number {x} is out of bounds for a {n}-card deck.")
                    return
                if val in user_perm:
                    print(f"Error: You entered {x} more than once.")
                    return
                user_perm.append(val)
                
            # AUTO-FILL: Add the remaining unmentioned cards to the bottom in their original order
            full_perm = user_perm.copy()
            for j in range(n):
                if j not in full_perm:
                    full_perm.append(j)
                    
            permutations.append(full_perm)
            print(f"  -> Rule saved! (Moves {len(user_perm)} specific cards, auto-fills the remaining {n - len(user_perm)})")
            
        # 3. Get the sequence of operations
        sequence_count = int(input("\nEnter number of shuffle operations to perform: ").strip())
        
        print("\nEnter the sequence of shuffles (e.g., type '1' to apply Shuffle #1):")
        for op in range(sequence_count):
            s = int(input(f"Operation {op + 1} - Apply shuffle #: ").strip())
            s -= 1  
            
            if s < 0 or s >= shuffle_count:
                print("Error: You selected a shuffle number that doesn't exist.")
                return
            
            # 4. Apply the shuffle using a temporary array
            temp_deck = ["" for _ in range(n)]
            for j in range(n):
                temp_deck[j] = deck[permutations[s][j]]
                
            deck = temp_deck
            print(f"  -> Successfully Applied Shuffle #{s + 1}")
            
        # 5. Print the final result
        print("\n=== Final Deck ===")
        for i, card in enumerate(deck):
            print(f"{i + 1}: {card}")
            
    except ValueError:
        print("\nError: Please enter valid integer numbers only.")

if __name__ == "__main__":
    solve_stack_em_up_flexible()