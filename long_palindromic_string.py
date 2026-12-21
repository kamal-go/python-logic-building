#Problem 11: Find the longest palindromic substring
#Write a Python program that accepts a string and finds the longest continuous substring that reads the same forward and backward.

# Find the longest palindromic substring

text = input("Enter the string : ").lower()
longest_palindrome = ""

for start in range((len(text))):
    for end in range(start+1, len(text)+1):
        word = text[start:end]
        reversed_word = word[::-1]
        if word == reversed_word and len(word) > len(longest_palindrome):
            longest_palindrome = word
print(f"Longest palindrome is {longest_palindrome} and its length is {len(longest_palindrome)}")

