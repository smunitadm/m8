# Clase que representa un usuario del sistema
class Usuario:
    def __init__(self, user_id, name, email, role="colaborador"):
        self.id = user_id
        self.name = name
        self.email = email
        self.role = role

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "role": self.role,
        }


# Clase que representa una tarea del sistema
class Tarea:
    def __init__(self, task_id, title, description, state="pending", assigned_to=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.state = state
        self.assigned_to = assigned_to

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "state": self.state,
            "assigned_to": self.assigned_to,
        }

# Clase que representa a un administrador
class Administrador(Usuario):
    def __init__(self, user_id, name, email):
        super().__init__(user_id, name, email, role="administrador")

    def puede_asignar_tareas(self):
        return True