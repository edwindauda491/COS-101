nupe_dictionary = {
    "gi": "Eat",
    "lo": "Go",
    "be": "Come",
    "sa": "Drink",
    "lele": "Sleep",
    "gi egi": "Eat food",
    "ka": "Read",
    "rubu": "Write",
    "gan magana": "Speak",
    "gba": "Hear",
    "le": "See",
    "ya": "Love",
    "kata": "House",
    "nyi": "Water",
    "kudi": "Money",
    "egi": "Child",
    "nna": "Mother",
    "nda": "Father",
    "dzuko": "Market",
    "eya": "Friend",
}

print(nupe_dictionary)

word = input("Enter a Nupe word: ").lower().strip()

if word not in nupe_dictionary:
    print(f"Sorry, we don't have '{word}' in the dictionary.")
else:
    print(nupe_dictionary[word])
