name = input("camelcase: ")
result = ""
for c in name:
    if c.isupper():
        result += "_" + c.lower()
    else:
        result += c
print(result)