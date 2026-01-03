user_input = input("Greeting: ").lower().strip()

if user_input.startswith("hello"):
    print("$0")
elif user_input.startswith("h"):
    print("$20")
else:
    print("$100")


#Another way:
"""
user_input = input("Greeting: ").lower()
if "hello" in user_input:
    print("$0")
elif user_input[0] == "h" and "hello" not in user_input:
    print("$20")
else:
    print("$100")
"""
