#10.Find the longest word in a sentence

sentence = input("Enter the sentence  ")

seperated_sentence = sentence.split()

longest = ""

for word in seperated_sentence:
        if len(word) > len(longest):                  #if current < len(word): this is the first logic but got this error     if current < len(word):
                longest = word

print(f"longest word is {longest}")