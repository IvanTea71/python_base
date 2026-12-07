import json

def open_file():
    with open("data.txt", "w") as file:
        file.write("hello world\n")
        file.write("how are you\n")
        file.write("what is your name\n")

def read_file():
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)

def append_to_file():
    with open("data.txt", "a") as file:
        file.write("1\n")
        file.write("2\n")

def read_line():
    with open("data.txt", "r") as file:
        for line in file:
            print(line, end="")

def read_binary():
    with open("data.txt", "rb") as file:
        with open("data_copy.txt", "wb") as copy:
            copy.write(file.read())

open_file()
read_file()
append_to_file()
read_line()
read_binary()