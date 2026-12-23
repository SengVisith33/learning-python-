def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percent would you like to give me? "))
    tip = dollars * percent 
    print(f"Leave ${tip:.2f}")

def dollars_to_float(c):
    c = c.replace("$", " ")
    return float(c)
def percent_to_float(c):
    c = c.removesuffix("%").strip()
    return float(c) / 100

main()

