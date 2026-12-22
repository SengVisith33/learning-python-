name = input("Input: ")
result = ""
for c in name:
    if c.lower() not in ["a", "e", "i", "o", "u"]:
        result = result + c
print("Output:", result)