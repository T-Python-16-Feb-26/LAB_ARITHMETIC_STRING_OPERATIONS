sentence = "Hello My Name Is Sadeem Alharbi, I Hope To Work In Tuwaiq Academy as a developer"
word = "Sadeem"
print ("length of sentence:", len(sentence))
print ("first index of word:", sentence.find(word))
print ("word count:", sentence.count(word))
print ("uppercase:", sentence.upper())
print ("lowercase:", sentence.lower())
new_sentense = sentence.replace(word, "developer")
print("after replacement:", new_sentense )
print("last character:", sentence[-1])