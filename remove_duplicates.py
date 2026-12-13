# Remove duplicate characters from a string

user_input = input("Enter a word: ")

result = ""
seen = set()

for i in user_input:
    if i not in seen:
        result+=i
        seen.add(i)
print(f"{result}")