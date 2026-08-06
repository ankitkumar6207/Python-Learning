# Remove duplicate words from a sentence
input 
"I love python python programming love"

# output 
"I love python programming"

sentence = "I love python python programming love"
result = []
for word in sentence.split():

    if word not in result:
        result.append(word)

print(" ".join(result))


result = ["I", "love", "python", "programming"]
print(" ".join(result)) # I love python programming
print(",".join(result)) # I,love,python








