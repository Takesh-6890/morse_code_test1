class MorseDecoder:
    def __init__(self):
        self.MORSE_CODE_DICT = {
            '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
            '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
            '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
            '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
            '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
            '--..': 'Z'
        }
        self.current_morse = ""

    def add_signal(self, signal):
        if signal == "dot":
            self.current_morse += "."
        elif signal == "dash":
            self.current_morse += "-"

    def decode(self):
        if self.current_morse in self.MORSE_CODE_DICT:
            letter = self.MORSE_CODE_DICT[self.current_morse]
            self.current_morse = ""
            return letter
        self.current_morse = ""
        return None

    def get_current_morse(self):
        return self.current_morse