def main():
    user = input("What's on your mind today? ")
    print(convert(user))

def convert(face):
    face = face.replace(":)", "🙂")
    face = face.replace(":(", "🙁")
    return face
main()
