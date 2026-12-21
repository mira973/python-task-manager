from tasks import add_task, show_tasks, edit_task, delete_task, complete_task
from journal import show_journal
from users import select_user


def main():
    username, role = select_user()
    print(f"Вы вошли как {username}. Роль: {role}")

    while True:
        print("\n--- Меню ---")

        if role in ("admin", "manager"):
            print("1. Создать задачу")

        print("2. Просмотреть задачи")

        if role in ("admin", "manager"):
            print("3. Редактировать задачу")

        if role in ("admin", "manager"):
            print("4. Удалить задачу")

        print("5. Выполнить задачу")

        if role == "admin":
            print("6. Просмотреть журнал")

        print("7. Сменить пользователя")

        print("0. Выйти")

        choice = input("Выберите действие: ")

        if choice == "0":
            print("Завершение программы")
            break
        elif choice == "1" and role in ("admin", "manager"):
            add_task()
        elif choice == "2":
            show_tasks(username, role)
        elif choice == "3" and role in ("admin", "manager"):
            edit_task()
        elif choice == "4" and role in ("admin", "manager"):
            delete_task()
        elif choice == "5":
            complete_task(username, role)
        elif choice == "6" and role == "admin":
            show_journal()
        elif choice == "7":
            username, role = select_user()
            print(f"Вы вошли как {username}. Роль: {role}")
        else:
            print("Неверный выбор или недостаточно прав.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nПрограмма принудительно остановлена.")