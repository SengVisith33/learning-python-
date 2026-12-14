def main():
    x = int(input("what is x? "))
    if even_is(x):
        print("Even")
    else:
        print("Odd")
def even_is(n):
    return n % 2 == 0

main()