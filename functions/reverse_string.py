# Write a function to reverse a string.

def reverse_string(text):
    reversed_text = ""

    for i in range(len(text)-1,-1,-1):
        reversed_text += text[i]

    return reversed_text

word = input("Enter a string: ")
print(f"Reverse 0f {word} : {reverse_string(word)}")