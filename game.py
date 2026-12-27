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


            


        











if __name__ == "__main__":
    print(get_masked_word("apple", ['a', 'p']))
    print(choose_word("Hard"))
    print(choose_word("Medium"))
    print(choose_word("Easy"))
