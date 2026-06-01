def solve_australian_voting():
    print("=== Australian Voting (Instant Runoff) ===")
    
    # 1. Get number of candidates
    while True:
        try:
            n = int(input("Enter the number of candidates: "))
            if n > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    # 2. Get candidate names
    candidates = []
    print("\nEnter the names of the candidates:")
    for i in range(n):
        name = input(f"Candidate {i + 1}: ").strip()
        candidates.append(name)

    # 3. Get ballots
    ballots = []
    print(f"\nEnter the ballots.")
    print(f"Format: Type the ranking numbers separated by spaces (e.g., '1 2 3').")
    print(f"Type 'DONE' when you are finished adding ballots.")
    
    ballot_count = 1
    while True:
        user_input = input(f"Ballot {ballot_count}: ").strip()
        
        # Check if user wants to stop
        if user_input.upper() == 'DONE':
            break
            
        parts = user_input.split()
        
        # Validate ballot length
        if len(parts) != n:
            print(f"  -> Error: You must rank exactly {n} candidates. Try again.")
            continue
            
        try:
            # Convert to 0-indexed integer lists
            ballot = [int(x) - 1 for x in parts]
            ballots.append(ballot)
            ballot_count += 1
        except ValueError:
            print("  -> Error: Please enter numbers only. Try again.")

    if not ballots:
        print("\nNo ballots were entered. Election cancelled.")
        return

    print("\n--- Processing Votes ---")
    
    # 4. Simulation Logic
    total_ballots = len(ballots)
    eliminated = set()

    while True:
        # Initialize vote counts for active candidates
        vote_counts = {i: 0 for i in range(n) if i not in eliminated}
        
        # Count top available preferences
        for ballot in ballots:
            for choice in ballot:
                if choice not in eliminated:
                    vote_counts[choice] += 1
                    break
        
        max_votes = max(vote_counts.values())
        min_votes = min(vote_counts.values())
        majority_threshold = total_ballots / 2
        
        # Condition A: Majority Winner
        if max_votes > majority_threshold:
            for c, v in vote_counts.items():
                if v == max_votes:
                    print(f"\n🏆 WINNER: {candidates[c]} (with {max_votes} votes)")
            break
            
        # Condition B: Tie
        if max_votes == min_votes:
            print("\n🤝 IT'S A TIE BETWEEN:")
            for c in vote_counts.keys():
                print(f"- {candidates[c]}")
            break
            
        # Condition C: Eliminate the lowest candidate(s)
        for c, v in list(vote_counts.items()):
            if v == min_votes:
                print(f"❌ Eliminating {candidates[c]} ({v} votes). Redistributing...")
                eliminated.add(c)

if __name__ == '__main__':
    solve_australian_voting()