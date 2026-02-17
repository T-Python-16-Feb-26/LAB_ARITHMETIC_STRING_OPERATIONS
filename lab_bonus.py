sentence = "We are about to finish the first week of the web development bootcamp using Python It has been an amazing experience full of learning and practice. I got familiar with programming basics, the Command Line, and Git/GitHub fundamentals. I am very excited for the upcoming weeks to apply everything I have learned on real projects."
word = "Python"

# Length of the sentence
print("Length of sentence:", len(sentence))

# Index of first occurrence of the word
print("Index of first occurrence of the word:", sentence.find(word))

# Number of times the word appears
count = sentence.count(word)
print(f"The word {word} appears {count} time(s) in the sentence.")

# Sentence in all uppercase
print("Uppercase:", sentence.upper())

# Sentence in all lowercase
print("Lowercase:", sentence.lower())

# Replace the word with a new word
new_sentence = sentence.replace(word, "Python3")
print("Sentence after replacement:", new_sentence)

# Last character of the sentence
print("Last character of the sentence:", sentence[-1])
