def print_instructions():
    print("=== Interactive Graphical Editor ===")
    print("RULES AND COMMANDS:")
    print("  I M N       - Create a new M x N canvas (M = columns, N = rows), colored 'O'.")
    print("  C           - Clear the canvas (reset all pixels to 'O').")
    print("  L X Y C     - Color the pixel at column X, row Y with color C.")
    print("  V X Y1 Y2 C - Draw a vertical line of color C in column X from row Y1 to Y2.")
    print("  H X1 X2 Y C - Draw a horizontal line of color C in row Y from col X1 to X2.")
    print("  F X Y C     - Fill the region (starting at X, Y) with color C.")
    print("  S Name      - Show/Save the canvas, printing the 'Name' followed by the grid.")
    print("  X           - Exit the editor.")
    print("--------------------------------------------------------------------------------\n")

def main():
    print_instructions()
    
    canvas = []
    m, n = 0, 0
    
    while True:
        try:
            # Prompt the user for a command
            line = input("Enter command: ").strip()
            if not line:
                continue
                
            parts = line.split()
            cmd = parts[0].upper()
            
            if cmd == 'X':
                print("Exiting Graphical Editor. Goodbye!")
                break
                
            elif cmd == 'I':
                if len(parts) < 3:
                    print("  -> Error: Format is 'I M N'")
                    continue
                m, n = int(parts[1]), int(parts[2])
                canvas = [['O' for _ in range(m)] for _ in range(n)]
                print(f"  -> Created {m}x{n} canvas.")
                
            elif cmd == 'C':
                if m > 0 and n > 0:
                    canvas = [['O' for _ in range(m)] for _ in range(n)]
                    print("  -> Canvas cleared.")
                else:
                    print("  -> Error: No canvas exists to clear. Use 'I M N' first.")
                    
            elif cmd == 'L':
                x, y, color = int(parts[1]), int(parts[2]), parts[3]
                if 1 <= x <= m and 1 <= y <= n:
                    canvas[y - 1][x - 1] = color
                else:
                    print("  -> Error: Coordinates out of bounds.")
                    
            elif cmd == 'V':
                x, y1, y2, color = int(parts[1]), int(parts[2]), int(parts[3]), parts[4]
                if 1 <= x <= m:
                    start_y, end_y = min(y1, y2), max(y1, y2)
                    for y in range(start_y, end_y + 1):
                        if 1 <= y <= n:
                            canvas[y - 1][x - 1] = color
                            
            elif cmd == 'H':
                x1, x2, y, color = int(parts[1]), int(parts[2]), int(parts[3]), parts[4]
                if 1 <= y <= n:
                    start_x, end_x = min(x1, x2), max(x1, x2)
                    for x in range(start_x, end_x + 1):
                        if 1 <= x <= m:
                            canvas[y - 1][x - 1] = color
                            
            elif cmd == 'F':
                x, y, color = int(parts[1]), int(parts[2]), parts[3]
                if 1 <= x <= m and 1 <= y <= n:
                    original_color = canvas[y - 1][x - 1]
                    
                    if original_color != color:
                        # Iterative DFS using a stack
                        stack = [(y - 1, x - 1)]
                        while stack:
                            r, c = stack.pop()
                            if canvas[r][c] == original_color:
                                canvas[r][c] = color
                                if r > 0: stack.append((r - 1, c))           # Up
                                if r < n - 1: stack.append((r + 1, c))       # Down
                                if c > 0: stack.append((r, c - 1))           # Left
                                if c < m - 1: stack.append((r, c + 1))       # Right
                else:
                    print("  -> Error: Coordinates out of bounds.")
                    
            elif cmd == 'S':
                if not canvas:
                    print("  -> Error: No canvas exists.")
                    continue
                name = " ".join(parts[1:]) if len(parts) > 1 else "Untitled"
                print(name)
                for row in canvas:
                    print("".join(row))
                    
            else:
                print(f"  -> Error: Unknown command '{cmd}'.")
                
        except ValueError:
            print("  -> Error: Invalid number provided in command arguments.")
        except IndexError:
            print("  -> Error: Missing arguments for the command.")
        except Exception as e:
            print(f"  -> Error: {e}")

if __name__ == "__main__":
    main()