from storage import read_users, save_user

# Leer todos los usuarios desde el archivo
users = read_users()


# Registrar usuario
def register_user(name, email, role="collaborator"):
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "role": role,
    }
    users.append(user)
    save_user(user)
    return user


# Listar usuarios
def list_users():
    return users
