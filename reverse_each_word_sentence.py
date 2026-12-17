#Reverse each word in a sentence
#Write a Python program that accepts a sentence from the user and reverses each individual word without changing the order of the words.
#eg: input=> Hello World , output=> olleH dlroW

sentence = input("Enter the sentence : ")

reversed_list =[]
splitted = sentence.split()

print(splitted)

for word in splitted:
    reversed_word = word[::-1]
    reversed_list.append(reversed_word)

print(reversed_list)
final_sentence = " ".join(reversed_list)
print(final_sentence)