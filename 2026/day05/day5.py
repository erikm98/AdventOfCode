import math
import argparse

def load_input(file_path:str) -> list[str]:
    with open(file_path, 'r') as f:
        buttons = f.read().replace('[','').replace(']','').split(" ")
    return buttons

def concatenate(screen:str, value:str) -> str:
    return str(int(screen + value))

def multiply(screen:str, value:str) -> str:
    return str(int(int(screen) * int(value)))

def divide(screen:str, value:str) -> str:
    return str(math.floor(int(screen) / int(value)))

def replace(screen:str, value1:str, value2:str) -> str:
    return str(int(screen.replace(value1, value2)))

def octal(screen:str) -> str:
    remainder = ''
    quotient = int(screen)
    while quotient != 0:
        remainder = str(quotient%8) + remainder
        quotient = quotient//8
    return remainder

def backspace(screen:str) -> str:
    return screen[:-1]

def press_button(number:str, button:str) -> str:
    if '*' in button:
        return multiply(number, button[-1])
    elif '/' in button:
        return divide(number, button[-1])
    elif '->' in button:
        return replace(number, button[0], button[-1])
    elif 'oct' in button:
        return octal(number)
    elif 'bksp' in button:
        return backspace(number)
    else:
        return concatenate(number, button)

def find_numbers(buttons: list[str], n_presses: float = 3) -> int:
    seen = {'0'}
    next_numbers = ['0']
    n_pressed = 0
    while len(next_numbers) > 0 and n_pressed < n_presses:
        previous_numbers = next_numbers
        next_numbers = []
        for number in previous_numbers:
            for button in buttons:
                if number == '0' and '0->' in button:
                    new_number = press_button(number, button)
                elif number == '0' and ('*' in button or '/' in button or '->' in button or 'oct' in button or 'bksp' in button):
                    continue
                elif len(number) <= 1 and 'bksp' in button:
                    continue
                else:
                    new_number = press_button(number, button)
                if new_number != '' and len(new_number) <= 4 and new_number not in seen:
                    seen.add(new_number)
                    next_numbers.append(new_number)
        n_pressed += 1
    return sum(int(n) for n in seen)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Making numbers with microwave')
    parser.add_argument('-i', '--input', type=str, required=True, help='Path to the input files containing microwave buttons.')
    args = parser.parse_args()

    buttons = load_input(args.input) 
    print(f"Sum of every number reachable after three presses is {find_numbers(buttons,3)}.")
    print(f"Sum of every number reachable after unlimited presses is {find_numbers(buttons,math.inf)}.")