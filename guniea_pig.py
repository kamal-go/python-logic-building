#practice
#1. Store the given string.
#2. Create a dictionary to store character frequencies.
#3. Iterate through the string character by character.
#4. Check whether the current character already exists in the dictionary.
#5. If it exists, increase its frequency by one.
#6. Otherwise, add it to the dictionary with an initial frequency of one.
#7. Iterate through the dictionary.
#8. Display only characters whose frequency is greater than one.

user_input = input("Enter a word : ") #mississippi
frequency = {}

for i in user_input:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
#print(frequency)
for key,value in frequency.items():
    if value>1:
        print(f"{key} : {value}")