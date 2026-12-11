# Write a function is_palindrome(text) that returns True if the string reads the same forward and backward, otherwise returns False.

def is_palindrome(text):
    text = text.lower()
    reversed_text = ""
    for i in range(len(text)-1,-1,-1):
        reversed_text += text[i]
    return reversed_text == text

text = input('Enter a string: ')
print(f"{text} is Pallindrome? {is_palindrome(text)}")