word = "banana"
unique_characters = set(word)
for alphabet in unique_characters:
    print(f"{alphabet} {word.count(alphabet)}")