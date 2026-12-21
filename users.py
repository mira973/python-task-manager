USERS = {
    "admin": "admin",
    "manager": "manager",
    "user": "user",
    "Miroslav":"user"
}


def select_user():
    while True:
        username = input("Введите имя пользователя: ")

        if username in USERS:
            return username, USERS[username]

        print("Пользователь не найден")