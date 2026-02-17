sentence = "Artificial Intelligence is an evolution that help human achieve their goals"
word = "evolution"
print (f"the lenght of sentence is:{len(sentence)}")
print(f"first occurrence index", sentence.find(word))
print(f"word counts:{sentence.count(word)}")
print(f"Uppercase:{sentence.upper()}")
print(f"Lowercase:{sentence.lower()}")
new_sentence = sentence.replace(word,"Progress")
print(f"new sentence:{new_sentence}")
print(f"last charecter: {sentence[-1]}")

