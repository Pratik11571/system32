BOARD_SIZE = 4

def compute_mine_counts(field):
    """Calculates the number of adjacent mines for every empty cell."""
    size = len(field)
    result = [[None] * size for _ in range(size)]

    for r in range(size):
        for c in range(size):
            # If it's a mine, keep it as a mine
            if field[r][c] == "*":
                result[r][c] = "*"
                continue
            
            # If it's an empty cell, check all 8 surrounding neighbors
            count = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < size and 0 <= nc < size and field[nr][nc] == "*":
                        count += 1
            result[r][c] = str(count)
    return result

def format_field(field):
    """Converts the 2D list back into a cleanly printed string."""
    return "\n".join("".join(row) for row in field)

def solve_minesweeper_interactive():
    # --- Input Instructions Printed by the Code ---
    print("=== Minesweeper Board Solver ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")
    print(f"INSTRUCTIONS:")
    print(f"Please enter your {BOARD_SIZE}x{BOARD_SIZE} minefield row by row.")
    print("  - Use '*' to represent a mine.")
    print("  - Use '.' to represent an empty space.\n")

    while True:
        field = []
        print(f"--- Enter New Board ---")
        
        # Read the board row by row
        is_exiting = False
        for i in range(BOARD_SIZE):
            while True:
                row = input(f"  Row {i+1}: ").strip()
                
                if row.lower() in ['exit', 'quit']:
                    print("Exiting solver. Goodbye!")
                    is_exiting = True
                    break
                
                # Input Validation
                if len(row) != BOARD_SIZE:
                    print(f"    -> Error: Row must be exactly {BOARD_SIZE} characters. Try again.")
                    continue
                
                valid = True
                for ch in row:
                    if ch not in ('*', '.'):
                        print(f"    -> Error: Invalid character '{ch}'. Use only '*' and '.'. Try again.")
                        valid = False
                        break
                
                # If everything is correct, save the row and move to the next one
                if valid:
                    field.append(list(row))
                    break
                    
        if is_exiting:
            break

        # Compute the numbers and display the solved board
        numbered = compute_mine_counts(field)
        print("\n  -> 🏆 SOLVED BOARD:")
        print("     " + format_field(numbered).replace("\n", "\n     "))
        print("\n" + "="*30 + "\n")

if __name__ == "__main__":
    solve_minesweeper_interactive()