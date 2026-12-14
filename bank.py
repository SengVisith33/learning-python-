greeting = input("Greeting").strip().lower()
if greeting.startswith("hello"):
    print("$0")
elif greeting.startswith("How you doing?"):
    print("$20")

else:
    print("$100")