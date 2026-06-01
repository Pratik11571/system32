import re

def solve_automated_judge():
    print("=== Automated Judge Script ===")
    print("Type '0' for the number of lines to exit.\n")
    
    run_number = 1
    
    while True:
        try:
            # 1. Get the Standard Solution (Answer Key)
            n_input = input(f"Run #{run_number} - Enter number of lines for Standard Solution (N): ").strip()
            if n_input.lower() in ['exit', 'quit']: break
            
            n = int(n_input)
            if n == 0:
                print("Exiting Judge. Goodbye!")
                break
                
            print(f"  -> Enter the {n} lines of the Standard Solution:")
            standard_lines = []
            for _ in range(n):
                standard_lines.append(input())
            
            # 2. Get the Team's Output (Submitted Answer)
            m_input = input(f"\nRun #{run_number} - Enter number of lines for Team Output (M): ").strip()
            m = int(m_input)
            
            print(f"  -> Enter the {m} lines of the Team Output:")
            team_lines = []
            for _ in range(m):
                team_lines.append(input())
                
            # 3. Core Logic: Compare the two outputs
            standard_text = "\n".join(standard_lines)
            team_text = "\n".join(team_lines)
            
            # Check for Accepted (Exact match)
            if standard_text == team_text:
                result = "Accepted"
            else:
                # Remove all whitespace (spaces, tabs, newlines) using Regex
                standard_raw = re.sub(r'\s+', '', standard_text)
                team_raw = re.sub(r'\s+', '', team_text)
                
                # Check for Presentation Error (Match after removing formatting)
                if standard_raw == team_raw:
                    result = "Presentation Error"
                else:
                    result = "Wrong Answer"
                    
            # 4. Print the final verdict
            print(f"\n  🏆 VERDICT FOR RUN #{run_number}: {result}")
            print("=" * 45 + "\n")
            
            run_number += 1
            
        except ValueError:
            print("  -> Error: Please enter valid integer numbers for line counts.\n")

if __name__ == "__main__":
    solve_automated_judge()