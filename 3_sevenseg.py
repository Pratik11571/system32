import sys

def print_lcd_number(number_str):
    """
    Prints a string of digits in a 7-segment LCD-style ASCII format.
    """
    if not number_str.isdigit():
        print("Error: Please enter numbers only.")
        return

    # Dictionary defining the 5 horizontal rows for each digit (0-9)
    lcd_map = {
        '0': [" - ", "| |", "   ", "| |", " - "],
        '1': ["   ", "  |", "   ", "  |", "   "],
        '2': [" - ", "  |", " - ", "|  ", " - "],
        '3': [" - ", "  |", " - ", "  |", " - "],
        '4': ["   ", "| |", " - ", "  |", "   "],
        '5': [" - ", "|  ", " - ", "  |", " - "],
        '6': [" - ", "|  ", " - ", "| |", " - "],
        '7': [" - ", "  |", "   ", "  |", "   "],
        '8': [" - ", "| |", " - ", "| |", " - "],
        '9': [" - ", "| |", " - ", "  |", " - "]
    }

    # Print the display row by row
    for row in range(5):
        row_output = []
        for digit in number_str:
            row_output.append(lcd_map[digit][row])
        print(" ".join(row_output))

def main():
    # Ask the user what they want to convert
    user_input = input("Enter the number you want to convert to LCD format: ").strip()
    
    if user_input:
        print("\n--- LCD Display ---")
        print_lcd_number(user_input)
    else:
        print("No input provided.")

if __name__ == "__main__":
    main()