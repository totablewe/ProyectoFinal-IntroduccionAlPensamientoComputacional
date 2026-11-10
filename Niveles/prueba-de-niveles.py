import json
import random

def load_words(difficulty):
    with open(f"{difficulty}.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["words"]


def select_word(difficulty):
    return random.choice(load_words(difficulty))


selected = select_word("ez")

print("Palabra:", selected["word"])
print("Pista:", selected["clue"])

selected = select_word("mdm")

print("Palabra:", selected["word"])
print("Pista:", selected["clue"])

selected = select_word("hrd")

print("Palabra:", selected["word"])
print("Pista:", selected["clue"])

selected = select_word("secret")

print("Palabra:", selected["word"])
print("Pista:", selected["clue"])