from main import load_key
from cryptography.fernet import Fernet


def authorization(login, password, fernet):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            outh_data = line.rstrip()
            lgn, pwd = outh_data.split("|")
            if password == fernet.decrypt(pwd.encode()).decode() and login == lgn:
                return True
    return False


def main():
    key = load_key()
    fernet = Fernet(key)
    while True:
        login = input("введите логин: ")
        password = input("введите пароль: ")
        if authorization(login, password, fernet):
            print("вы авторизованны")
            break
        else:
            print("такого пользователя нету")


if __name__ == '__main__':
    main()
