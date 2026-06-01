from collections import Counter

# Dictionary to translate the numeric rank into the hand's actual name
HAND_NAMES = {
    9: "Royal Flush",
    8: "Straight Flush",
    7: "Four of a Kind",
    6: "Full House",
    5: "Flush",
    4: "Straight",
    3: "Three of a Kind",
    2: "Two Pairs",
    1: "One Pair",
    0: "High Card"
}

def evaluate_hand(hand):
    """
    Evaluates a 5-card poker hand and returns a comparable score.
    Returns a tuple: (Rank_Integer, [List_of_Tiebreaker_Values])
    """
    value_map = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, 
                 '9': 9, 'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}
    
    values = [value_map[card[0]] for card in hand]
    suits = [card[1] for card in hand]
    
    values.sort(reverse=True)
    
    is_flush = len(set(suits)) == 1
    is_straight = len(set(values)) == 5 and (values[0] - values[-1] == 4)
    
    counts = Counter(values)
    sorted_counts = sorted(counts.items(), key=lambda x: (x[1], x[0]), reverse=True)
    tiebreakers = [item[0] for item in sorted_counts]
    
    # Determine the Hand Category Rank
    if is_straight and is_flush and values[0] == 14: # Ace high straight flush
        rank = 9  
    elif is_straight and is_flush:
        rank = 8  
    elif sorted_counts[0][1] == 4:
        rank = 7  
    elif sorted_counts[0][1] == 3 and sorted_counts[1][1] == 2:
        rank = 6  
    elif is_flush:
        rank = 5  
    elif is_straight:
        rank = 4  
    elif sorted_counts[0][1] == 3:
        rank = 3  
    elif sorted_counts[0][1] == 2 and sorted_counts[1][1] == 2:
        rank = 2  
    elif sorted_counts[0][1] == 2:
        rank = 1  
    else:
        rank = 0  
        
    return (rank, tiebreakers)

def solve_poker_detailed():
    print("=== Poker Hands Evaluator ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")
    
    while True:
        p1_input = input("Enter Player 1's 5 cards: ").strip().upper()
        if p1_input in ['EXIT', 'QUIT']: break
        p1_hand = p1_input.split()
        if len(p1_hand) != 5:
            print("  -> Error: Enter exactly 5 cards.\n")
            continue
            
        p2_input = input("Enter Player 2's 5 cards: ").strip().upper()
        if p2_input in ['EXIT', 'QUIT']: break
        p2_hand = p2_input.split()
        if len(p2_hand) != 5:
            print("  -> Error: Enter exactly 5 cards.\n")
            continue

        try:
            # Evaluate hands
            p1_score = evaluate_hand(p1_hand)
            p2_score = evaluate_hand(p2_hand)
            
            # Extract the string names of the hands for printing
            p1_hand_name = HAND_NAMES[p1_score[0]]
            p2_hand_name = HAND_NAMES[p2_score[0]]
            
            # Print exactly what each player has
            print(f"  -> Player 1 has: {p1_hand_name}")
            print(f"  -> Player 2 has: {p2_hand_name}")
            
            # Compare and declare the winner
            if p1_score > p2_score:
                print(f"  🏆 RESULT: Player 1 wins with a {p1_hand_name}!\n")
            elif p2_score > p1_score:
                print(f"  🏆 RESULT: Player 2 wins with a {p2_hand_name}!\n")
            else:
                print(f"  🤝 RESULT: Tie! (Both have exactly matching {p1_hand_name}s).\n")
                
        except KeyError:
            print("  -> Error: Invalid card entered. Use format ValueSuit (e.g., 'TH', 'AS', '2D').\n")

if __name__ == "__main__":
    solve_poker_detailed()