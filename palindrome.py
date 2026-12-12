
word = input("Enter the word : ").lower().replace(" ","")
reversed_word = word[-1::-1]
if word == reversed_word:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")