#Problem 11: Find the longest palindromic substring
#Write a Python program that accepts a string and finds the longest continuous substring that reads the same forward and backward.

# Find the longest palindromic substring

text = "llmlllmmmm"       #input("Enter a string: ")

longest_palindrome = ""

for start in range(len(text)):  
    for end in range(start + 1, len(text) + 1):
        substring = text[start:end]

        reversed_substring = substring[::-1]

        if substring == reversed_substring:

            if len(substring) > len(longest_palindrome):
                longest_palindrome = substring

if longest_palindrome:
    print("Longest palindrome:", longest_palindrome)
    print("Length:", len(longest_palindrome))
else:
    print("No palindrome found.")