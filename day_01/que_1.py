sentence = input("Enter a sentence: ")
char = len(sentence)
words = len(sentence.split())
vowel = 0

for ch in sentence:
    if ch in "aeiou":
        vowel += 1

print("Number of Characters: ",char)
print("Number of words: ",words)
print("Number of vowels: ",vowel)