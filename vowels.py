word = "Banana"
print("banana".startswith("b"))
print("banana".startswith("ba"))
print("banana".startswith("banan"))
print("banana".startswith("a"))

word = input("word: ")
if word.startswith("b"):
    print("Word that start with b")

else:
    print("word that not start with b")

word = input("word: ").strip().lower()

if word.startswith("a"):
    print("word that start with a")
else:
    print("something else")
