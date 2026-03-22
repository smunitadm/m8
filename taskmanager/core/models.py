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