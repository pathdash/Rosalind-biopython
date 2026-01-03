def main():
    user_input = input("Expression: ")
    print(mathematics(user_input))

def mathematics(expression):
    x, y, z = expression.split(" ")
    x = int(x)
    z = int(z)
    
    match(y):
        case '+':
            output = x + z
        case '-':
            output = x - z
        case '*':
            output = x * z
        case '/':
            output = x / z
    return f"{output:.1f}"

main()

#another way of putting it:

"""
def main():
    user_input = input("Expression: ")
    result = mathematics(user_input)
    print(result)

def mathematics(expression):
    x, y, z = expression.split(" ")
    x = int(x)
    z = int(z)

    if y == "+":
        output = x + z
    elif y == "-":
        output = x - z
    elif y == "*":
        output = x * z
    elif y == "/":
        if z != 0:
            output = x / z
        else:
            print("second value (z) can't be zero.")

    return f"{output:.1f}"

main()

"""
