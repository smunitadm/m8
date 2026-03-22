# Tareas en memoria
tasks = []

# Crear tarea
def create_task(title, description):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "state": "pending",
        "assigned_to": None
    }
    tasks.append(task)
    return task

# Listar tareas
def list_tasks():
    return tasks

# Asignar tarea
def assign_task(task_id, user_id):
    for task in tasks:
        if task["id"] == task_id:
            task["assigned_to"] = user_id
            return task
    return None

# Actualizar estado de tarea
def update_state_task(task_id, new_state):
    for task in tasks:
        if task["id"] == task_id:
            task["state"] = new_state
    return None