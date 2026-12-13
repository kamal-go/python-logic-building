#Count vowels and consonants

word = "Programming"

vowels = 0
consonants = 0

for i in word:
    if i in "aeiou":
        vowels+=1
    else:
        consonants+=1
print(f"Vowels: {vowels} and Consonants: {consonants} ")