import random


def get_masked_word(secret_word, guessed_letters):
    result = []
    for letter in secret_word:
        if letter in guessed_letters:
            result.append(letter)
        else:
            result.append("_")
    
    return " ".join(result)

def is_word_guessed(secret_word, guessed_letters):
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True

def choose_word(difficulty="Medium", filepath="words.txt"):
    difficulty = difficulty.strip().lower()
    if difficulty == "easy":
        min_len = 4
        max_len = 6
    elif difficulty == "medium":
        min_len = 7
        max_len = 9
    elif difficulty == "hard":
        min_len = 10
        max_len = 12
    else:
        raise ValueError("Unknown difficulty")
    
    words = []

    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
            word = line.strip().lower()
            if min_len <= len(word) <= max_len:
                words.append(word)
    
    return random.choice(words)

class Hangman:
    def __init__(self, difficulty="medium", max_attempts=6):
        self.difficulty = difficulty.lower()
        self.secret_word = choose_word(self.difficulty)
        self.max_attempts = max_attempts
        self.attempts_left = max_attempts
        self.guessed_letters = []
        self.status = "playing"
        
    def get_state(self):
        state =  {"masked_word": get_masked_word(self.secret_word, self.guessed_letters),
                "guessed_letters": self.guessed_letters,
                "attempts_left": self.attempts_left,
                "max_attempts": self.max_attempts,
                "status": self.status,
                #"state": {}
                }
        if self.status != "playing":
            state["secret_word"] = self.secret_word
        return state
    
    def guess(self, letter):
        if self.status != "playing":
            raise ValueError("game is already over")
        letter = letter.strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            raise ValueError("please enter a single letter")
        if letter in self.guessed_letters:
            raise ValueError("letter already guessed")
        self.guessed_letters.append(letter)
        if letter not in self.secret_word:
            self.attempts_left -= 1
        if is_word_guessed(self.secret_word, self.guessed_letters):
            self.status = "won"
        elif self.attempts_left <= 0:
            self.status = "lost"
            
        return self.get_state()
    
        
            


        











if __name__ == "__main__":
    game = Hangman("easy")
    print("Secret", game.secret_word)
    print(game.guess("e"))
    
