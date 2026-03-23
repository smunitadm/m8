from storage import read_tasks, save_task, save_all_tasks
from validation import validate_task_data, validate_state, ValidationError

# Leer todas las tareas desde el archivo
tasks = read_tasks()


# Crear tarea con validaciones
def create_task(title, description):
    validate_task_data(title, description)

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "state": "pending",
        "assigned_to": None,
    }
    tasks.append(task)
    save_task(task)
    return task


# Listar tareas
def list_tasks():
    return tasks


# Actualizar tarea completa
def update_task(task_id, state=None, assigned_to=None):
    for task in tasks:
        if task["id"] == task_id:
            if state is not None:
                validate_state(state)
                task["state"] = state
            if assigned_to is not None:
                task["assigned_to"] = assigned_to
            save_all_tasks(tasks)
            return task
    raise ValidationError("La tarea no existe.")


# Asignar tarea
def assign_task(task_id, user_id):
    for task in tasks:
        if task["id"] == task_id:
            task["assigned_to"] = user_id
            save_all_tasks(tasks)
            return task
    raise ValidationError("La tarea no existe.")


# Actualizar estado de tarea
def update_state_task(task_id, new_state):
    validate_state(new_state)

    for task in tasks:
        if task["id"] == task_id:
            task["state"] = new_state
            save_all_tasks(tasks)
            return task
    raise ValidationError("La tarea no existe.")