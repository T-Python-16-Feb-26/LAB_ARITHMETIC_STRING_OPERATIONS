my_sentence = "Success is built on daily discipline, quiet persistence, " \
"and the courage to keep going when progress feels invisible"

word = "courage"

print("Length of my_sentence:",len(my_sentence))
print("first occurrence index:",my_sentence.index(word))
print("number of occurrences:",my_sentence.count(word))
print("uppercase version:",my_sentence.upper())
print("lowercase version:",my_sentence.lower())
my_new_sentence = my_sentence.replace(word, "perseverance")
print("new sentence:", my_new_sentence)
print("last character of my_sentence:", my_sentence[-1])