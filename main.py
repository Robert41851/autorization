from cryptography.fernet import Fernet
import os


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)


def load_key():
    with open("key.key", "rb") as f:
        get_key = f.read()
        return get_key


def add(fernet):
    login = input("введите логин: ")
    password = input("введите пароль: ")
    with open("password.txt", "w") as f:
        f.write(f"{login}|{fernet.encrypt(password.encode()).decode()}")


def view(fernet):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            outh_data = line.rstrip()
            login, pwd = outh_data.split("|")
            print(f"логин: {login} пароль: {fernet.decrypt(pwd.encode()).decode()}")


def main():
    if not os.path.exists("key.key"):
        write_key()
    key = load_key()
    fernet = Fernet(key)
    while True:
        menu = input("1 чтобы добавить пароль, 2 чтобы посмотреть существующие, 3 чтобы выйти: ")
        if menu == "1":
            add(fernet)
        elif menu == "2":
            view(fernet)
        elif menu == "3":
            break
        else:
            print("такого варианта нет")


if __name__ == '__main__':
    main()
