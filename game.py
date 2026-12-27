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
        










'''
if __name__ == "__main__":
    print(get_masked_word("apple", ['a', 'p']))
'''