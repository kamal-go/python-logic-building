word = "aabbcd"
frequency = {}

for i in word:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
for key,value in frequency.items():
    if value == 1:
        print(key)
        break