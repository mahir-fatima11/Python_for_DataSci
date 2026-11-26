#Create a dictionary that counts the occurrences of each word in the following list. Then create
#a list containing the words that occur more than once.
words = ["model", "data", "python", "data","model", "analysis", "data"]
frequence = {}
repeated = []
for word in words:
    frequence[word] = frequence.get(word, 0) + 1
    if frequence[word]>1:
        repeated.append(word)
print(f"Frequency: {frequence}")
print(f"Repeated Words: {repeated}")


