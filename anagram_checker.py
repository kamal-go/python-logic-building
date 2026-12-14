#Write a Python program that accepts two strings and checks whether they are anagrams.
#An anagram is formed when two strings contain exactly the same characters with exactly the same frequencies, but in a different order.
# example : listen and silent, race and care

word1 = input("Enter the first word: ").lower().replace(" ","")
word2 = input("Enter the second word: ").lower().replace(" ","")

dict1 = {}
dict2 = {}

for char in word1:
    if char in dict1:
        dict1[char]+=1
    else:
        dict1[char]=1

for char in word2:
    if char in dict2:
        dict2[char]+=1
    else:
        dict2[char]=1

if dict1==dict2:
    print("The strings are anagrams.")
else:
    print("The strings are not the anagrams.")