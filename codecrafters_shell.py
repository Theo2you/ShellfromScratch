import sys

import shutil

def type_command(userInput):
    parts = userInput.split()
    args = parts[1]

    if args in commands:
        print(f"{args} is a shell builtin")
    else:
        print(f"{args}: not found")


commands = {
    "exit": lambda userInput: sys.exit(0),
    "echo": lambda userInput: print(userInput[5:]),
    "type": type_command, # Changed from lambda
}


def main():
    runningLoop = True

    while runningLoop:
        sys.stdout.write("$ ")

        userInput = input()

        found = False

        for command in commands:
            if userInput.startswith(command):
                commands[command](userInput)
                found = True
                break
        
        if not found:
                print(f"{userInput}: command not found")


if __name__ == "__main__":
    main()
