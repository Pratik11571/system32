def parse_time(time_str):
    """Converts HH:MM string to total minutes since midnight."""
    h, m = map(int, time_str.split(':'))
    return h * 60 + m

def format_time(minutes):
    """Converts total minutes back to HH:MM format."""
    h = minutes // 60
    m = minutes % 60
    return f"{h:02d}:{m:02d}"

def solve_longest_nap_interactive():
    print("=== Longest Nap Calculator ===")
    print("Timeline bounds: 10:00 to 18:00")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    day_number = 1
    
    while True:
        print(f"--- Schedule for Day #{day_number} ---")
        user_input = input("Enter the number of appointments (or type 'exit'): ").strip()
        
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting calculator. Have a good nap!")
            break
            
        try:
            n = int(user_input)
            if n < 0:
                print("  -> Error: Number of appointments cannot be negative.\n")
                continue
                
            appointments = []
            
            if n > 0:
                print(f"\nEnter the {n} appointments.")
                print("Format: 'Start_Time End_Time Task_Name' (e.g., '10:00 11:00 Meeting')")
                
            # Read each appointment individually
            valid_day = True
            for i in range(n):
                apt_line = input(f"  Appointment {i+1}: ").strip()
                parts = apt_line.split()
                
                if len(parts) < 2:
                    print("  -> Error: You must provide at least a start time and an end time. Restarting day...\n")
                    valid_day = False
                    break 
                
                start_time = parse_time(parts[0])
                end_time = parse_time(parts[1])
                appointments.append((start_time, end_time))
            
            # If there was an error typing the appointments, skip the math and restart
            if not valid_day:
                continue

            # --- Core Logic ---
            appointments.sort()
            longest_nap = 0
            nap_start = 0
            
            current_time = 600  # 10:00 in minutes
            end_of_day = 1080   # 18:00 in minutes
            
            for start, end in appointments:
                if start > current_time:
                    gap = start - current_time
                    if gap > longest_nap:
                        longest_nap = gap
                        nap_start = current_time
                if end > current_time:
                    current_time = end
                    
            if end_of_day > current_time:
                gap = end_of_day - current_time
                if gap > longest_nap:
                    longest_nap = gap
                    nap_start = current_time
                    
            start_str = format_time(nap_start)
            
            # --- Output Results ---
            print("\n  -> RESULT:")
            if longest_nap >= 60:
                h = longest_nap // 60
                m = longest_nap % 60
                print(f"     Day #{day_number}: the longest nap starts at {start_str} and will last for {h} hours and {m} minutes.\n")
            else:
                print(f"     Day #{day_number}: the longest nap starts at {start_str} and will last for {longest_nap} minutes.\n")
                
            day_number += 1

        except ValueError:
            print("  -> Error: Please enter valid numbers and HH:MM time formats.\n")
        except Exception as e:
            print(f"  -> Error: {e}\n")

if __name__ == '__main__':
    solve_longest_nap_interactive()