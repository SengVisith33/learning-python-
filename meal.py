def main():
    time = input("What time is it? ").strip()
    hours = convert(time)

    if hours >= 7 and hours <= 8:
        print("breakfast time")
    elif hours >= 12 and hours <= 13:
        print("lunch time")

    elif hours >= 18 and hours <= 19:
        print("dinner time")

    else:
        print("Not eating yet")
    
def convert(time):
    hours, minutes = time.split(":")
    hours = int(hours)
    minutes = int(minutes)
    return hours + minutes /60

main()