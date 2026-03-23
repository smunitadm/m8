from validation import ValidationError
from storage import initialize_files
from users import register_user, list_users
from tasks import create_task, list_tasks, assign_task, update_state_task

# Inicializar archivos del sistema
initialize_files()


# Desplegar menú principal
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

        try:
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
                print("Tarea asignada:", task)

            elif option == "6":
                task_id = int(input("ID de la tarea: "))
                state = input("Nuevo estado (pending/in_progress/completed): ")
                task = update_state_task(task_id, state)
                print("Estado actualizado:", task)

            elif option == "7":
                print("Saliendo del sistema")
                break

            else:
                print("Opción no válida")

        except ValidationError as error:
            print(f"Error: {error}")

        except ValueError:
            print("Error: debes ingresar un valor válido.")


show_menu()