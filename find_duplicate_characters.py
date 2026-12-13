#Find duplicate characters

word = "banana"
frequency = {}

for char in word:
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char] = 1
for key,value in frequency.items():
    if value>1:
        print(key)
        