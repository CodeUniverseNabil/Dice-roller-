import random

while True:
    command = input("Type 'roll' to roll the dice or 'exit' to quit: ")

    if command == "roll":
        total = random.randint(1, 6)

        if total == 1:
            print("""┌─────┐
│     │
│  ●  │
│     │
└─────┘""")

        elif total == 2:
            print("""┌─────┐
│ ●   │
│     │
│   ● │
└─────┘""")

        elif total == 3:
            print("""┌─────┐
│ ●   │
│  ●  │
│   ● │
└─────┘""")

        elif total == 4:
            print("""┌─────┐
│ ● ● │
│     │
│ ● ● │
└─────┘""")

        elif total == 5:
            print("""┌─────┐
│ ● ● │
│  ●  │
│ ● ● │
└─────┘""")

        elif total == 6:
            print("""┌─────┐
│ ● ● │
│ ● ● │
│ ● ● │
└─────┘""")

    elif command == "exit":
        print("Dice roller exited")
        break

    else:
        print("Invalid command ❌, type 'roll' or 'exit'")
