def main():
    user_input = input("What time is it? ")
    new_time = convert(user_input)

    if 7 <= new_time <= 8:
        print("breakfast time")
    elif 12 <= new_time <= 13:
        print("lunch time")
    elif 18 <= new_time <= 19:
        print("dinner time")
    else:
        print("", end="")

def convert(time):
    h, m = time.split(":")
    h = float(h) # h as hour
    m = float(m) #m as minute

    #format z as ##:##
    z = f"{h}.{m}"
    converted_time = h + m / 60  #30 / 60 = 0.5

    return converted_time

if __name__ == "__main__":
    main()
