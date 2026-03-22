from storage import initialize_files
from users import register_user, list_users
from tasks import create_task, list_tasks, assign_task, update_state_task

# Inicializar archivos del sistema
initialize_files()


# Desplegar menú
def show_menu():
    while True:
        print("\nGestor de Tareas Colaborativo")
        print("1. Registrar usuario")
        print("2. Listar usuarios")
        print("3. Crear tarea")
        print("4. Listar tareas")
        print("5. Asignar tarea")
        print("6. Actualizar estado de tarea")
        print("7. Salir")

        option = input("Selecciona una opción: ")

        if option == "1":
            name = input("Nombre: ")
            email = input("Correo: ")
            role = input("Rol (administrador/colaborador): ")
            user = register_user(name, email, role)
            print("Usuario registrado:", user)

        elif option == "2":
            print("\nUsuarios registrados:")
            for user in list_users():
                print(user)

        elif option == "3":
            title = input("Título: ")
            description = input("Descripción: ")
            task = create_task(title, description)
            print("Tarea creada:", task)

        elif option == "4":
            print("\nTareas en sistema:")
            for task in list_tasks():
                print(task)

        elif option == "5":
            task_id = int(input("ID de la tarea: "))
            user_id = int(input("ID del usuario: "))
            task = assign_task(task_id, user_id)
            if task:
                print("Tarea asignada:", task)
            else:
                print("No se encontró la tarea.")

        elif option == "6":
            task_id = int(input("ID de la tarea: "))
            state = input("Nuevo estado (pending/in progress/completed): ")
            task = update_state_task(task_id, state)
            if task:
                print("Estado actualizado:", task)
            else:
                print("No se encontró la tarea.")

        elif option == "7":
            print("Saliendo del sistema")
            break

        else:
            print("Opción no válida")


show_menu()
