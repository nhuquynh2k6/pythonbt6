ls1 = ["M", "na", "i", "Ke"]
ls2 = ["y", "me", "s", "lly"]
result = [a + b for a, b in zip(ls1, ls2)]
sentence = " ".join(result)
print(sentence)
