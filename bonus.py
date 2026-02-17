quote = "I thought I knew who I was, but now I wonder if I ever did."
word = "wonder"
print("Sentence: " + quote)
print("The word:" , word)
print("Length of sentence is" , len(quote))
print("Index of word (" + word + ") in the sentence is in", quote.find(word))
#print(quote[38:45])
print("The number of times the word (" + word + ") appears in the sentence is " , quote.count(word))
print("Sentence in uppercase: " + quote.upper())
print("Sentence in lowercase: " + quote.lower())
print("The word (" +  word + ") replaced with (forgot): " + quote.replace(word, "forgot"))
print("Last charecter in the sentence is: " + quote[-1])