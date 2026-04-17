def key_value(sentence):
    freq = {}
    for ch in sentence:
        if ch != " ":
            freq[ch] = freq.get(ch, 0) + 1
    return freq


# Example test
sentence = "hello world"
result = key_value(sentence)

print("Sentence:", sentence)
print("Character frequency:", result)