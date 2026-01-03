def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave {tip:.2f}")

def dollars_to_float(str_dollar):
    dollar_wo_sign = str_dollar.replace("$", "")
    float_dollar = float(dollar_wo_sign)
    return float_dollar

def percent_to_float(str_percent):
    percent_wo_sign = str_percent.replace("%", "")
    float_percent = float(percent_wo_sign)
    return float_percent/100

if __name__ == "__main__":
    main()
