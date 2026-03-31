# PROJECT NAME
# CALCULATOR WITH HISTORY
# CONCEPT
# 1 INPUT : To get the user operation or command
# 2 Function : To organize code calculating , showing history etc.
# 3 condition : to decide what to do calculating , showing clear,
# 4 file handling : to save laod clear history in text file .
# 5 loops handling : to keep the programe ranning untill user exist .
# 6 basic math : for calculator  operatioin +,-,*,\ .
history_file = "history.txt"

def show_history():
    file = open(history_file, 'r')
    lines = file.readlines()
    if len(lines) == 0:
        print("no history found")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()


def clear_history():
    file = open(history_file, 'w')
    print("history cleared")
    file.close()


def save_to_history(equation, result):
    file = open(history_file, 'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()


def calculate(user_input):
    parts = user_input.split()

    if len(parts) != 3:
        print("invalid input. use format: number operator number")
        return

    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("cannot divide by zero")
            return
        result = num1 / num2
    else:
        print("invalid operator. use + - * /")
        return

    if int(result) == result:
        result = int(result)

    print("result:", result)
    save_to_history(user_input, result)


def main():
    print("-- simple calculator (type history, clear, exit) --")

    while True:
        user_input = input("enter calculation (*,-,+,/): ")

        if user_input == "exit":
            print("good bye")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)


main()







