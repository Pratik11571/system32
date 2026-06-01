def solve_wertyu():
    # This string represents the exact order of keys on a QWERTY keyboard
    # Note: \\ is used to represent a single backslash in Python
    keyboard_layout = "`1234567890-=QWERTYUIOP[]\\ASDFGHJKL;'ZXCVBNM,./"
    
    print("=== WERTYU Keyboard Decoder ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")
    
    while True:
        # 1. Get the mistyped message from the user
        mistyped_message = input("Enter the mistyped message: ").upper()
        
        # Check if they want to exit
        if mistyped_message in ['EXIT', 'QUIT']:
            print("Exiting Decoder. Goodbye!")
            break
            
        decoded_message = ""
        
        # 2. Process each character in the message
        for char in mistyped_message:
            if char == ' ':
                # Spaces remain unchanged
                decoded_message += ' '
            else:
                # Find the character in our keyboard layout
                index = keyboard_layout.find(char)
                
                # If we found it, replace it with the character to its left (index - 1)
                if index > 0:
                    decoded_message += keyboard_layout[index - 1]
                else:
                    # If it's an unknown character (or somehow the very first key), leave it alone
                    decoded_message += char
                    
        # 3. Output the result
        print(f"  -> Decoded Message: {decoded_message}\n")

if __name__ == "__main__":
    solve_wertyu()