prog_language = "Python is a powerful and versatile programming language widely used for web development and data science"
word_language = "programming"
print("Length of the sentence is:",len(prog_language))
print("The first word in the sentence is:",prog_language[0:6])
print("The number of times the word appers in the sentence is:",prog_language.count(word_language))
print("The sentence by Uppercase letters:",prog_language.upper())
print("The sentence by Lowercase letters:",prog_language.lower())
new_sentence = prog_language.replace("Python","Java")
print("The new sentence :",new_sentence)
print("The last letter of the sentence is :",new_sentence[-1])
