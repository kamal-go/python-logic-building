#creating this code using terminal no IDE is used
#find the longest palindrome from a string

text = input("Enter the string : ")
longest_palindrome = ""
for start in range(len(text)):
	for end in range(start+1, len(text)+1):
		word = text[start:end]
		rev_word = word[::-1]
		if word == rev_word and len(word)>len(longest_palindrome):
			longest_palindrome = word
print(longest_palindrome)
