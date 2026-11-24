word = input("Enter a word: ") or "python"

print("Word: ", word)
print("Length of the word: ", len(word))

Characters = list(word)
print("Characters in the given word: ", Characters)

pairs = list(zip(Characters, range(len(Characters))))
print("Character pairs: ", pairs)

Adjpairs = list(zip(Characters, Characters[1:]))
print("Adjacent character pairs: ", Adjpairs)