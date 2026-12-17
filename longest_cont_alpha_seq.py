#Find the longest continuous alphabetical sequence in ascending order.

text = "abcabcdeabcedfabclmnopqrstuvwxyz"
current = ""
longest = ""

for char in text:
    if current == "":
        current = char
    elif ord(char) == ord(current[-1])+1:
        current += char
    else:
        current = char

    if len(current)>len(longest):
        longest = current

print(f"{longest} and length is {len(longest)}")