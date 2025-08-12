def is_anagram(word1, word2):
    return sorted(word1.lower()) == sorted(word2.lower())

# User input
name1 = input("Enter a name: ")
name2 = input("Enter another name: ")

if is_anagram(name1, name2):
    print("Yes! It's an anagram.")
else:
    print("No, not an anagram.")