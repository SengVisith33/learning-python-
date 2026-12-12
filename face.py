def main():
    text = input("how are you today? ")
    print(convert(text))

def convert(text):
    text = text.replace("good", "😊")
    text = text.replace("bad", "😢")
    return text 
main()