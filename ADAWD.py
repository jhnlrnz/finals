

def main_menu():
    print("================================")
    print(" 🐍 PYTHON LESSON GUIDE ")
    print("================================")
    print("[1] = Introduction")
    print("[2] = What is Programming?")
    print("[3] = Python Print Syntax")
    print("[4] = Python Comments")
    print("[5] = Variables and Data Types")
    print("[6] = Arithmetic Operators")
    print()
    print("📘 MIDTERM LESSONS")
    print("[7] = Input Functions")
    print("[8] = f-String")
    print("[9] = Conditional Statement")
    print()
    print("📕 FINAL LESSONS")
    print("[10] = Looping")
    print()
    print("❌ [0] = Exit")
    print("================================")



input("Press ENTER to go to the MAIN MENU...")

while True:
    main_menu()


    choi = int(input("ENTER YOUR LESSON CHOICE [1-10 or 0 to Exit]: "))


    if choi == 0:
        print(" Thank you for trying Python Lesson Guide"
              "! Goodbye!")
        break

    elif choi == 1:
        print("\n📗 PRELIM - INTRODUCTION")
        print("Python is a popular programming language.\nPython can be used on a server to create web applications.")
        print("Example: print('Hello, World!') → Output: Hello, World!\n")

    elif choi == 2:
        print("\n📗 PRELIM - WHAT IS PROGRAMMING?")
        print("Programming is the process of designing, writing, testing, and maintaining a set of instructions (code)")
        print("that a computer can execute to perform tasks or solve problems.")
        print("It involves using programming languages (like Python, Java, or C++).\n")

    elif choi == 3:
        print("\n📗 PRELIM - PYTHON PRINT SYNTAX")
        print("Python syntax can be executed by writing directly in the command line.")
        print("Example:\nif 5 > 2:\n    print('Five is greater than two!')\n")

    elif choi == 4:
        print("\n📗 PRELIM - PYTHON COMMENTS")
        print("Comments explain code and make it readable.")
        print("They start with a # symbol and are ignored by Python.")
        print("Example:\n# This is a comment\nprint('Hello, World!')\n")

    elif choi == 5:
        print("\n📗 PRELIM - VARIABLES AND DATA TYPES")
        print("A variable is created when you assign a value to it.")
        print("Example:\nx = 5\ny = 'John'\nprint(x)\nprint(y)")
        print("\nPython built-in data types include:")
        print("Text: str | Numeric: int, float, complex | Sequence: list, tuple, range")
        print("Mapping: dict | Set: set, frozenset | Boolean: bool | None: NoneType\n")

    elif choi == 6:

        print("\n📗 PRELIM - ARITHMETIC OPERATORS")
        print("+  Addition        x + y")
        print("-  Subtraction     x - y")
        print("*  Multiplication  x * y")
        print("/  Division        x / y")
        print("%  Modulus         x % y")
        print("** Exponentiation  x ** y")
        print("// Floor Division  x // y\n")

    elif choi == 7:
        print("\n📘 MIDTERM - INPUT FUNCTIONS")
        print("The input() function allows programs to take user input as a string.")
        print("Example:\nname = input('Enter your name: ')\nprint(f'Hello {name}!')\n")

    elif choi == 8:
        print("\n📘 MIDTERM - f-STRING")
        print("f-strings embed expressions inside string literals using {}.")
        print("Example:\nname = 'Alice'\nage = 25\nprint(f'My name is {name} and I am {age} years old.')\n")

    elif choi == 9:
        print("\n📘 MIDTERM - CONDITIONAL STATEMENT")
        print("Conditional statements allow programs to make decisions based on conditions.")
        print("Example:\na = 33\nb = 200\nif b > a:\n    print('b is greater than a')\n")

    elif choi == 10:
        print("\n📕 FINAL - LOOPING")
        print("A for loop is used to iterate over a sequence like a list or string.")
        print("Example:\nfruits = ['apple', 'banana', 'cherry']\nfor fruit in fruits:\n    print(fruit)")
        print("Output:\napple\nbanana\ncherry\n")

    else:
        print("❌ Invalid Input! Please choose between 1 and 10.\n")

    input("Press ENTER to return to the MAIN MENU...")
