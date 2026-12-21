from storage import save_tasks, load_tasks
from journal import log_action
from users import USERS

tasks = load_tasks()

def add_task():
    title = input('Введите название задачи: ')
    description = input('Введите описание задачи: ')

    assigned_to = input("Кому назначить задачу: ")

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "description": description,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)
    log_action(f"Создана задача #{task['id']}: {task['title']}")

    print("Задача успешно создана!")

def show_tasks(username, role):
    if role == "user":
        available_tasks = [
            task for task in tasks
            if task.get("assigned_to") == username
        ]
    else:
        available_tasks = tasks

    if not available_tasks:
        print("Список задач пуст")
        return

    for task in available_tasks:
        status = "Выполнена" if task["completed"] else "Не выполнена"

        print(f"\nID: {task['id']}")
        print(f"Название: {task['title']}")
        print(f"Описание: {task['description']}")
        print(f"Исполнитель: {task.get('assigned_to', 'Не назначен')}")
        print(f"Статус: {status}")
        print("-" * 30)

def edit_task():
    task_id = int(input("Введите ID задачи: "))

    for task in tasks:
        if task["id"] == task_id:
            title = input("Введите новое название: ")
            description = input("Введите новое описание: ")

            print("Доступные пользователи:", ", ".join(USERS))
            assigned_to = input("Введите нового исполнителя: ")

            if assigned_to not in USERS:
                print("Пользователь не найден")
                return

            task["title"] = title
            task["description"] = description
            task["assigned_to"] = assigned_to

            save_tasks(tasks)
            log_action(f"Изменена задача #{task['id']}: {task['title']}")

            print("Задача успешно изменена!")
            return

    print("Задача не найдена")

def delete_task():
    task_id = int(input("Введите ID задачи: "))

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            log_action(f"Удалена задача #{task['id']}: {task['title']}")
            print("Задача успешно удалена!")
            return

    print("Задача не найдена")

def complete_task(username, role):
    task_id = int(input("Введите ID задачи: "))

    for task in tasks:
        if task["id"] == task_id:

            if role == "user" and task.get("assigned_to") != username:
                print("Недостаточно прав")
                return

            if task["completed"]:
                print("Задача уже выполнена")
                return

            task["completed"] = True
            save_tasks(tasks)

            log_action(f"Выполнена задача #{task['id']}: {task['title']}")
            print("Задача успешно выполнена!")
            return

    print("Задача не найдена")
