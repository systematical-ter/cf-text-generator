from typing import List

class TextHandler:
    names: List[str]

    def __init__(self, text: str):
        def get_name(char: str):
            if char == ":" :
                return "colon"
            elif char == "'":
                return "apostrophe"
            elif char == "-":
                return "dash"
            elif char == "=":
                return "equals"
            elif char.isalpha():
                return char.lower() if char.isupper() else f"{char}l"
            elif char == " ":
                return " "
            else :
                raise ValueError(f"Unknown character {char} received...")
            
        self.names = [get_name(char) for char in text]