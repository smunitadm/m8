import csv
import os

# Obtener la ruta base del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Ruta de los archivos
USERS_FILE = os.path.join(DATA_DIR, "users.txt")
TASKS_FILE = os.path.join(DATA_DIR, "tasks.txt")


def create_file(path):
    """Crear un archivo vacío si no existe."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8"):
            pass


# Inicializar archivos del sistema
def initialize_files():
    create_file(USERS_FILE)
    create_file(TASKS_FILE)


# Asegurar archivos al cargar el módulo
initialize_files()


def _clean_value(value):
    """Normalizar valores leídos desde txt/csv o líneas antiguas mal formateadas."""
    value = value.strip()
    if value.startswith("("):
        value = value[1:]
    if value.endswith(")"):
        value = value[:-1]
    value = value.strip().strip("\"").strip("'")
    return value


# Guardar un registro en el archivo de usuarios
def save_user(user):
    create_file(USERS_FILE)
    with open(USERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([user["id"], user["name"], user["email"], user["role"]])


# Guardar un registro en el archivo de tareas
def save_task(task):
    create_file(TASKS_FILE)
    with open(TASKS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            task["id"],
            task["title"],
            task["description"],
            task["state"],
            task["assigned_to"],
        ])


# Reescribir todos los usuarios
def save_all_users(users):
    create_file(USERS_FILE)
    with open(USERS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for user in users:
            writer.writerow([user["id"], user["name"], user["email"], user["role"]])


# Reescribir todas las tareas
def save_all_tasks(tasks):
    create_file(TASKS_FILE)
    with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for task in tasks:
            writer.writerow([
                task["id"],
                task["title"],
                task["description"],
                task["state"],
                task["assigned_to"],
            ])


# Leer todos los usuarios desde el archivo
def read_users():
    create_file(USERS_FILE)
    users = []

    with open(USERS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue
            data = [_clean_value(value) for value in row]
            if len(data) >= 4:
                try:
                    user = {
                        "id": int(data[0]),
                        "name": data[1],
                        "email": data[2],
                        "role": data[3],
                    }
                    users.append(user)
                except ValueError:
                    continue
    return users


# Leer todas las tareas desde el archivo
def read_tasks():
    create_file(TASKS_FILE)
    tasks = []

    with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue
            data = [_clean_value(value) for value in row]
            if len(data) >= 5:
                try:
                    assigned_to = None if data[4] in ("", "None", "none") else int(data[4])
                    task = {
                        "id": int(data[0]),
                        "title": data[1],
                        "description": data[2],
                        "state": data[3],
                        "assigned_to": assigned_to,
                    }
                    tasks.append(task)
                except ValueError:
                    continue
    return tasks


# Actualizar una tarea ya existente
def update_task(updated_task):
    tasks = read_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == updated_task["id"]:
            tasks[i] = updated_task
            save_all_tasks(tasks)
            return updated_task
    return None

# Actualizar un usuario ya existente
def update_user(updated_user):
    users = read_users()
    for i, user in enumerate(users):
        if user["id"] == updated_user["id"]:
            users[i] = updated_user
            save_all_users(users)
            return updated_user
    return None

# Eliminar un usuario por id
def delete_user(user_id):
    users = read_users()
    filtered_users = [user for user in users if user["id"] != user_id]

    if len(filtered_users) == len(users):
        return False

    save_all_users(filtered_users)
    return True

# Eliminar una tarea por id
def delete_task(task_id):
    tasks = read_tasks()
    filtered_tasks = [task for task in tasks if task["id"] != task_id]

    if len(filtered_tasks) == len(tasks):
        return False

    save_all_tasks(filtered_tasks)
    return True