hausa_dictionary = {
 "Ci": "Eat",
 "Je": "Go",
 "Zo": "Come",
 "Sha": "Drink",
 "Bacci": "Sleep",
 "Ci abinci": "Eat food",
 "Karanta": "Read",
 "Rubuta": "Write",
 "Magana": "Speak",
 "Ji": "Hear",
 "Gani": "See",
 "So": "Love",
 "Gida": "House",
 "Ruwa": "Water",
 "Kudi": "Money",
 "Yaro": "Child",
 "Uwa": "Mother",
 "Uba": "Father",
 "Kasuwa": "Market",
 "Aboki": "Friend",
}
print(hausa_dictionary)

word = input("Enter a word: ").lower()

if word not in hausa_dictionary:
    print(f"sorry, we dont have {word} in the dictionary")
else:
    print(hausa_dictionary[word])

